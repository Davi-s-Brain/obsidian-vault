---
name: anki-process
description: "Processa nota bruta de estudo end-to-end: split 1→N, gera notas principais + flashcards, arquiva bruta, atualiza MOC. Combina anki-generator + anki-moc-update."
usage: |
  /anki-process <nota_bruta> [--deck <baralho>] [--materia <matéria>] [--split] [--dry-run]
arguments:
  - name: nota_bruta
    description: "Nome do arquivo da nota bruta em 1 - Notas brutas/ (sem extensão ou com .md)"
    required: true
  - name: deck
    description: "Nome do baralho Anki (padrão: deduzido da matéria)"
    required: false
  - name: materia
    description: "Nome da matéria para MOC (padrão: OAC II)"
    required: false
  - name: split
    description: "Forçar split multi-tópico mesmo se parecer 1 tópico"
    required: false
    default: false
  - name: dry-run
    description: "Mostrar plano sem gravar arquivos"
    required: false
    default: false
---

# Command: anki-process

Processa uma nota bruta de estudo completa:

1. **Leia a nota bruta** em `1 - Notas brutas/<nota_bruta>.md`
2. **Identifique tópicos** — se `--split` ou 3+ seções `##` independentes → modo split 1→N
3. **Execute @anki-generator** para cada tópico → cria notas em `6 - Notas principais/`
4. **Arquive a bruta** em `2 - Referências/Aula Bruta/` com links para todas as notas criadas
5. **Colete metadados** de cada nota criada (título, resumo, num_cards, tópico nº)
6. **Execute @anki-moc-update** para sincronizar `4 - Indexes/MOC - <matéria>.md`
7. **Relatório final** — lista de notas criadas/atualizadas, cards gerados, MOC atualizado

## Exemplos

```bash
# Padrão (OAC II, split automático)
/anki-process "Processadores Paralelos II"

# Forçar split
/anki-process "Nova Aula" --split

# Matéria/baralho customizados
/anki-process "Aula 1" --materia "Redes" --deck "Redes II"

# Dry-run para ver plano antes
/anki-process "Aula 2" --dry-run
```

## Fluxo Interno (para o orchestrator)

```mermaid
graph TD
    A[Ler nota bruta] --> B{3+ seções ## independentes\nou --split?}
    B -->|Sim| C[Modo Split 1→N]
    B -->|Não| D[Modo 1→1]
    C --> E[@anki-generator por tópico]
    D --> E
    E --> F[Criar notas principais\nem 6 - Notas principais/]
    F --> G[Arquivar bruta em\n2 - Referências/Aula Bruta/]
    G --> H[Coletar: título, resumo,\nnum_cards, tópico nº]
    H --> I[@anki-moc-update]
    I --> J[MOC sincronizado]
    J --> K[Relatório final]
```

## Notas

- Requer skills `anki-generator` e `anki-moc-update` instaladas
- Estrutura de pastas esperada (padrão vault OAC II):
  ```
  1 - Notas brutas/
  2 - Referências/Aula Bruta/
  4 - Indexes/MOC - <matéria>.md
  6 - Notas principais/
  5 - Templates/Nota Principal.md
  ```
- Se `--dry-run`: apenas imprime plano (quais notas seriam criadas, linhas do MOC que mudariam)
- Cards contados via `^q-...` IDs ou contagem de linhas `::` / `==` na seção `## Ação`
- IDs de cards novos **não** recebem `^q-...` (plugin atribui no sync)
- Cards existentes **preservam** `^q-...` e bloco `flashcards:` do YAML