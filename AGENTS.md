# Vault: notas de estudo

## Antes de varrer o vault

Consulte o grafo de links antes de usar grep/busca cega:

- `.opencode/vault-graph.json` — nós (pasta, tags), arestas por wikilink, backlinks, órfãs, hubs, links quebrados.
- Regenere após editar notas: `python3 .opencode/vault-graph.py` (`--check` = exit 1 se desatualizado).

Fluxo: ache a nota por título/tag → siga `backlinks` (quem cita) e as arestas de saída → só então leia os arquivos. `4 - Indexes/` são os MOCs (pontos de entrada por matéria). `5 - Templates/` é modelo, ignore no conteúdo.

## Grafo semântico (já construído)

`graphify-out/` tem o grafo com conceitos, comunidades e relações (`graph.json`, `GRAPH_REPORT.md`, `graph.html`; 259 nós, 507 arestas, 14 comunidades, 81 notas).

Responda perguntas de conteúdo direto no grafo: `graphify query "<pergunta>"`, `graphify path "<a>" "<b>"`, `graphify explain "<nó>"` (rode na raiz do vault; `graphify-out/.graphify_python` guarda o interpretador).

Para estrutura (quem cita quem, órfãs, links quebrados) continue usando `.opencode/vault-graph.json` antes de partir pro grep; para conteúdo use o Graphify. Diagnóstico fica em `graphify-out/GRAPH_REPORT.md` (God Nodes, Surprising Connections, Ambiguous Edges, Knowledge Gaps).

Custo: a extração foi feita inline pelo agente (sem API key, sem custo) — refazer depois de mudar muitas notas custa tokens do modelo da sessão.
