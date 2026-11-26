#!/usr/bin/env python3
"""Grafo de links do vault (wikilinks + tags), sem LLM.

Uso:
  python3 .opencode/vault-graph.py            # (re)gera .opencode/vault-graph.json
  python3 .opencode/vault-graph.py --check    # confere se está atualizado (exit 1 se não)
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(__file__).resolve().parent / "vault-graph.json"
SKIP = {".git", ".obsidian", ".trash", ".opencode", "Excalidraw"}
SKIP_FILES = {"AGENTS.md", "CLAUDE.md"}
LINK = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]")
TAG = re.compile(r"(?<![\w/`])#([\wÀ-ÿ/-]{2,})")
FM = re.compile(r"\A---\n(.*?)\n---\n", re.S)


def note_files():
    for p in ROOT.rglob("*.md"):
        if not SKIP.intersection(p.relative_to(ROOT).parts) and p.name not in SKIP_FILES:
            yield p


def build():
    files = list(note_files())
    # nome do arquivo (sem .md, minúsculo) e caminho relativo sem extensão -> caminho relativo
    by_name, by_path = {}, {}
    for p in files:
        rel = str(p.relative_to(ROOT))
        by_name.setdefault(p.stem.lower(), []).append(rel)
        by_path[rel[:-3].lower()] = rel

    nodes, edges, unresolved = {}, [], []
    for p in files:
        rel = str(p.relative_to(ROOT))
        text = p.read_text(encoding="utf-8", errors="replace")
        body = text
        tags = set()
        if m := FM.match(text):
            for line in m.group(1).splitlines():
                if line.strip().lower().startswith("tags:"):
                    tags.update(t.strip(" []\"'") for t in re.split(r"[,\s]+", line.split(":", 1)[1]) if t.strip(" []\"'"))
            body = text[m.end():]
        tags.update(t.rstrip("/") for t in TAG.findall(body))
        nodes[rel] = {"folder": str(Path(rel).parent), "tags": sorted(tags)}

        seen = set()
        for raw in LINK.findall(body):
            target = raw.strip().rstrip("\\").lower()
            cands = by_name.get(target, [])
            same = [c for c in cands if str(Path(c).parent) == str(Path(rel).parent)]
            hit = (
                by_path.get(target)
                or (same or cands or [None])[0]  # Obsidian: mesmo diretório primeiro
            )
            if hit == rel:
                continue
            if hit is None:
                unresolved.append({"from": rel, "link": raw.strip()})
                continue
            if (rel, hit) in seen:
                continue
            seen.add((rel, hit))
            edges.append({"from": rel, "to": hit})

    backlinks = {n: [] for n in nodes}
    for e in edges:
        backlinks[e["to"]].append(e["from"])

    return {
        "nodes": nodes,
        "edges": edges,
        "backlinks": backlinks,
        "orphans": sorted(n for n in nodes if not backlinks[n] and not any(e["from"] == n for e in edges)),
        "hubs": sorted(((len(backlinks[n]) + sum(1 for e in edges if e["from"] == n), n) for n in nodes), reverse=True)[:15],
        "unresolved": unresolved,
    }


def main():
    data = build()
    if "--check" in sys.argv:
        old = json.loads(OUT.read_text()) if OUT.exists() else None
        return 0 if old == json.loads(json.dumps(data)) else 1
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(data['nodes'])} notas, {len(data['edges'])} links, "
          f"{len(data['orphans'])} órfãs, {len(data['unresolved'])} links quebrados -> {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
