# Processamento Paralelo

## Classificação dos processadores:
- Uma instrução, um dado → Uni-processador
- Uma instrução, muitos dados → Máquina vetorial
- Muitas instruções, um dado → Multi-processador simétrico
  - Acesso à memória não uniforme
  - Memória Compartilhada
- Muitas instruções, muitos dados
  - Memória distribuída: Clusters

## Processos Cooperantes:
- Processos que trabalham juntos num programa
- Cooperam compartilhando uma região da memória
- Mecanismos de sincronização

## Baramento
[imagem de dois quadrados conectados por linhas]

## Mesmo Sistema Operacional [OpenCode, faz um esquema de Vários processadores, memória compartilhada]

## Um chip, vários processadores: (SMP - Symmetric Multiprocessor)
- Miniaturização
- Simétrico: mesma capacidade
- Mais processadores, um só chip.
- Comunicação via memória compartilhada

---

## UMA: Uniform Memory Access
- Mesmo tempo de acesso à memória

## NUMA: Non Uniform Memory Access (MIMD) - Cluster
- Acesso Não Uniforme à Memória
- Computador completo: Processador, memória e disco
- Cada computador é um nó, conectados pela rede

## Multiprocessadores simétrico (SMP)
- Todos os processadores compartilham acesso a dispositivos de I/O
- Crescimento incremental, aumentam os contíguos
- Escalabilidade

## Considerações Sistema Operacional
- Tolerância a falhas
- Sincronização das tarefas
- Gerenciamento de memória

## Pirâmide da Memória [OP, explique] Otimiza Caso Comum

---

A imagem mostra uma página preta com um padrão de pontos brancos distribuídos uniformemente. Não há texto, gráficos ou outros elementos visíveis na imagem.