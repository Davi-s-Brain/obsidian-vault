# Vault: notas de estudo

## Antes de varrer o vault

Consulte o grafo de links antes de usar grep/busca cega:

- `.opencode/vault-graph.json` — nós (pasta, tags), arestas por wikilink, backlinks, órfãs, hubs, links quebrados.
- Regenere após editar notas: `python3 .opencode/vault-graph.py` (`--check` = exit 1 se desatualizado).

Fluxo: ache a nota por título/tag → siga `backlinks` (quem cita) e as arestas de saída → só então leia os arquivos. `4 - Indexes/` são os MOCs (pontos de entrada por matéria). `5 - Templates/` é modelo, ignore no conteúdo.

## Grafo semântico (opcional, custa tokens)

A skill `graphify` (instalada em `~/.claude/skills/graphify`) gera grafo com entidades, comunidades e `query/path/explain`. Use só quando o grafo de links não bastar — extração semântica é feita por LLM.
