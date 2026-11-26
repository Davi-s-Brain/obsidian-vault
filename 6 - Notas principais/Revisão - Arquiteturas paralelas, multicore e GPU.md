---
date: 2026-11-26
tags:
  - arquitetura
  - computadores
  - paralelismo
  - multicore
  - gpu
  - revisao
status: rascunho
matéria: OAC II
aliases:
  - revisão arquiteturas paralelas
  - multicore e GPU
---

# Revisão — Arquiteturas paralelas, multicore e GPU

## Resumo
Consolidação das notas de OAC II sobre paralelismo: do ILP (pipeline, superescalar, SMT) ao TLP (threads/multicore) e ao paralelismo de sistema (SMP/UMA, NUMA, clusters), incluindo coerência de cache e computação vetorial/GPU. A prova usa **esquemas simplificados**: dado um desenho, dizer *qual máquina é* e *o que ela pode ou não fazer* — por isso a tabela de decisão no fim vale mais que a decoreba.

---

## 1. O mapa em uma tela

```
Desempenho = (Instruções) × CPI × Período do clock      ← denominador comum de tudo

NÍVEIS DE PARALELISMO (do menor para o maior)
ILP  ── pipeline ──► superescalar ──► SMT (threads no mesmo core)
TLP  ── threads em 1 core (concorrência) ──► multicore (paralelismo real)
Sistema ── SMP/UMA ──► NUMA ──► cluster (memória distribuída)
Dados ── SIMD ──► processador matricial ──► GPU
```

Fio condutor da matéria: **todo ganho de paralelismo é limitado por dependência, comunicação e coerência.** Pipeline esbarra em hazards; multicore esbarra em coerência de cache; cluster esbarra na rede.

---

## 2. Do ILP ao TLP

### 2.1 Pipeline
- Sobreposição temporal: cada instrução em um estágio diferente ao mesmo tempo. 5 estágios MIPS: **IF, ID, EX, MEM, WB**.
- Ganho ideal ≈ nº de estágios; na prática limitado por **hazards**: estrutural (disputa de recurso), dados (RAW), controle (branch).
- Soluções: **forwarding/bypass** (resultado da ALU direto para quem precisa), **previsão de desvio**, adiantamento da resolução, **loop buffer**.

### 2.2 Superescalar
- 2+ pipelines/unidades de execução em paralelo → mais de uma instrução por ciclo.
- Explora **ILP**: instruções independentes (load, store, desvio) disparadas juntas.
- **Superescalar × superpipeline**: superescalar = mais *largura* (instruções/ciclo); superpipeline = mais *profundidade* (estágios menores → clock maior).
- Limites: hazards + **dependência de saída (WAW)** e **antidependência (WAR)**.
  - Antidependência só aparece quando relaxamos a **ordem de terminação**.
  - Dependência de saída aparece quando relaxamos a **ordem de iniciação**.
- Mecanismos: **renomeação de registradores** (resolve WAW/WAR), **janela de instruções** (> 8), iniciação fora de ordem, commit em ordem.
- Política de iniciação: ordem de **busca**, de **execução** e de **atualização**.

### 2.3 SMT (Simultaneous Multithreading / Hyper-Threading)
- Várias threads por **mesmo core**, compartilhando as unidades funcionais; preenche bolhas que uma única thread deixaria.
- **Multithreading ≠ paralelismo de thread**: em single-core é *concorrência* por time-slicing; paralelismo real exige multi-core (ou SMT, que sobrepõe threads no hardware).

### 2.4 Equação e Amdahl
- `T = NI × CPI × período` (cuidado: **período = 1/frequência**, não a taxa — a anotação de aula diz "taxa do relógio" e induz a erro).
- **Lei de Amdahl**: ganho máximo = `1 / (fração serial + fração paralela/nº processadores)`. 10% serial → teto de 10×, por mais cores que se adicionem. É a resposta para "por que não escala linearmente?".

---

## 3. Classificação de Flynn

| Classe | Fluxo de instruções | Fluxo de dados | Exemplo |
|---|---|---|---|
| **SISD** | 1 | 1 | uniprocessador clássico |
| **SIMD** | 1 | múltiplos | processador vetorial, GPU |
| **MISD** | múltiplos | 1 | raro (tolerância a falhas) |
| **MIMD** | múltiplos | múltiplos | SMP, NUMA, clusters, multicore |

⚠️ **Pegadinha da aula**: a nota bruta listou SMP e NUMA sob MISD. Pertença correta: **MIMD**. Cluster também é MIMD, com memória distribuída.

---

## 4. Arquitetura de memória (o "qual máquina é essa?")

| Modelo | Memória | Latência de acesso | Como reconhecer no desenho |
|---|---|---|---|
| **UMA / SMP** | compartilhada, um espaço de endereçamento | **uniforme** para todos os processadores | N processadores idênticos + barramento único + memória central |
| **NUMA** | particionada por nó, espaço único | **não uniforme** (local < remoto) | cada processador com memória "colada", interligados por rede/barramento escalável |
| **Cluster** | distribuída, **sem** espaço compartilhado por hardware | depende da rede | computadores completos (CPU + memória + I/O) + interconnect |

- **SMP**: comunicação barata por memória compartilhada; exige sincronização (locks, semáforos) e **coerência de cache**; escalabilidade limitada pelo barramento.
- **NUMA**: evolui do SMP para mitigar o gargalo de barramento; coerência ainda por hardware.
- **Cluster**: surgiu em meados dos anos 1990 como alternativa de melhor custo/benefício; escalabilidade e HA; **a placa/interconnect é o componente crítico** (latência e banda definem o teto).

### Clusters — arquitetura em 3 camadas (Buyya, 1999)
1. **Aplicação** — onde o código roda (MPI/PVM).
2. **Middleware** — comunicação, escalonamento global, checkpoint/migração; faz N máquinas parecerem 1.
3. **Infraestrutura** — nós + rede de alta velocidade (Myrinet, InfiniBand, 10Gb+ Ethernet).

### Clusters — 5 métodos de clustering

| Método | Ideia | Prós | Contras |
|---|---|---|---|
| **Secundário passivo** (passive standby) | secundário só assume na falha | simples | caro (secundário ocioso) |
| **Secundário ativo** | secundário também processa | custo menor | complexidade maior |
| **Servidores separados** | discos próprios + cópia contínua | alta disponibilidade | sobrecarga de rede/servidores |
| **Conectados aos discos** | cada um com seus discos; falha → outro assume | menos cópia, menos rede | exige RAID/espelhamento |
| **Discos compartilhados** | acesso simultâneo aos mesmos discos | baixa carga, risco baixo | exige **lock manager** (+ RAID/espelho) |

- Trade-off permanente entre **escalabilidade, desempenho, confiabilidade e tolerância a falhas**.
- SO de cluster: detecção de falhas, balanceamento de carga, manter a ilusão de máquina única.

---

## 5. Multicore e coerência de cache

### 5.1 O problema
Cada core tem cache privado (L1, às vezes L2). Escrita em um cache **não** aparece automaticamente nos outros → leituras retornam dado *stale*.
- **Write-back** agrava: bloco sujo fica só no cache local até ser expulso.
- **Write-through** propaga sempre, mas gera tráfego excessivo.

### 5.2 Software × hardware
- **Software (compilador/SO)**: detecta conflitos em tempo de compilação; decisões **conservadoras** (ex.: marcar dados compartilhados como *non-cacheable*) → cache subutilizado.
- **Hardware (protocolos)**: decisão em tempo de execução, transparente, uso eficiente do cache. É o caminho moderno.

### 5.3 Protocolos

| | **Diretório** | **Snooping / monitoração** |
|---|---|---|
| Onde fica o estado | estrutura central (na memória) com *sharers* | bits de estado em cada cache (MESI) |
| Comunicação | requisição ponto a ponto ao diretório | todos observam o barramento |
| Escala | **grande escala** (NUMA, clusters); sem broadcast | pequeno/médio porte (barramento único) |
| Ponto fraco | diretório vira gargalo/carga central | tráfego de broadcast |

### 5.4 Write-invalidate (padrão)
- **Múltiplos leitores, um escritor.**
- Escritor invalida as cópias dos outros; próxima leitura gera miss e busca a versão atualizada (intervention).
- Vantagem sobre **write-update**: manda só o sinal de invalidação (pequeno), não o bloco inteiro → menos tráfego.
- **MESI**: Modified, Exclusive, Shared, Invalid — os 4 estados que implementam isso.

### 5.5 Hierarquia
- L1 **dividida**: dados (leitura/escrita → problema de coerência) e instruções (somente leitura).
- L2/L3: maiores, mais lentas, compartilhadas entre cores (L3 tipicamente *shared*); com o tempo o cache cresceu e ganhou núcleos.
- ⚠️ **Conferir com a professora**: a anotação de aula diz "L2 mais próximo, mais rápido e mais caro" — o padrão é **L1 mais próximo/rápido**, L2 depois, L3 compartilhada. Responda o que ela ensinou, mas saiba o padrão.

---

## 6. Computação vetorial e GPU

- Caso comum é **escalar**; problemas **vetoriais** justificam hardware dedicado.
- **Processador matricial**: foco em blocos vetoriais; **não inclui processador escalar** — só executa as partes vetoriais do programa.
- **Registradores vetoriais**: valores contíguos na memória; operações item a item → **SIMD**.
- Duas implementações de hardware:
  - **ALU com pipeline** (estágios encadeados, um elemento por estágio);
  - **ALUs paralelas** (várias unidades operando ao mesmo tempo).
- **GPU**: paralelismo massivo, muitas unidades simples, alta vazão para dados homogêneos.
  - ⚠️ **Frase da aula para a prova**: "a GPU é a otimização de **E/S**, não da computação vetorial". Se a questão cobrar a visão da disciplina, use essa formulação (e complemente: na prática ela executa kernels SIMT/SIMD em massa).

---

## 7. Tabela de decisão — "que máquina é essa?"

| Se o desenho mostra… | É | Pode / não pode |
|---|---|---|
| 1 PC, 1 ALU, 1 fluxo | SISD | nada em paralelo; ganho só por clock/organização |
| 1 PC/instrução, várias ALUs sobre vetores | SIMD / vetorial | mesma operação em N dados; **não** executa fluxos independentes (sem branches divergentes eficientes) |
| N processadores + 1 memória + barramento | SMP/UMA | compartilham dados barato; **limitado** pelo barramento e exige coerência |
| N processadores + memórias locais + interconnect | NUMA | acesso local rápido, remoto lento; coerência por hardware |
| N computadores completos + rede | Cluster | escala e tolera falha; **não** tem memória compartilhada por hardware → mensagens explícitas (MPI) |
| Vários PCs com caches privados e um diretório central | Multiprocessador com protocolo de diretório | escala grande; diretório pode virar gargalo |
| Vários PCs com caches "escutando" o barramento | Snooping | simples e rápido; não escala além do barramento |
| 1 core com múltiplos PCs/registradores lógicos | SMT | sobrepõe threads no mesmo core; ganho depende do ILP disponível |

---

## 8. Pegadinhas que já apareceram nas notas

1. **SMP/NUMA são MIMD**, não MISD.
2. **Multithreading não é paralelismo** em single-core — é concorrência.
3. **Antidependência (WAR)** → relaxamento da **terminação**; **dependência de saída (WAW)** → relaxamento da **iniciação**. Trocar as duas é o erro clássico.
4. **Write-invalidate ≠ write-update**: invalidar é mais barato que propagar dados.
5. **Diretório × snooping**: diretório = escala; snooping = barramento.
6. **Cluster não compartilha memória por hardware** (memória distribuída); SMP compartilha.
7. **Tempo = NI × CPI × período** (não multiplicar pela frequência).
8. **GPU = E/S** (enquadramento da disciplina), apesar de executar SIMD massivo.
9. **Processador matricial não tem processador escalar** — ele só faz a parte vetorial.
10. **Amdahl** limita o speedup; pipeline/superescalar não escapam da fração serial.

---

## 9. Auto-teste (clique para revelar)

> [!question]- 1. Por que um superescalar precisa de renomeação de registradores?
> Para eliminar **WAW** (dependência de saída) e **WAR** (antidependência) que aparecem quando se relaxa a ordem de iniciação/terminação; mapeia registradores lógicos em físicos distintos.

> [!question]- 2. Diferencie superescalar de superpipeline.
> Superescalar aumenta a **largura** (2+ pipelines, mais instruções por ciclo). Superpipeline aumenta a **profundidade** (mais estágios, clock mais alto). Ganhos por caminhos diferentes.

> [!question]- 3. O que caracteriza SMP e onde ele trava?
> Processadores idênticos compartilhando a mesma memória e I/O, com acesso uniforme (UMA). Trava no **barramento/memória** e no custo de coerência; escalabilidade limitada.

> [!question]- 4. Quando NUMA é preferível ao SMP?
> Quando muitos processadores tornam o barramento único inviável: particiona a memória por nó, acesso local mais rápido, coerência por hardware, escala maior ao custo de latência remota.

> [!question]- 5. Qual o problema central da coerência de cache e por que write-back piora?
> Cópias divergentes do mesmo bloco em caches privados. Write-back mantém o valor novo só no cache local até a expulsão, então os demais veem dado velho na memória.

> [!question]- 6. Diretório ou snooping: qual usar em 64 processadores? E em 4?
> 64 → **diretório** (broadcast não escala; diretório rastreia sharers). 4 → **snooping** no barramento (simples e de baixa latência).

> [!question]- 7. Como funciona write-invalidate e por que gasta menos que write-update?
> O escritor invalida as cópias dos outros caches; a próxima leitura vira miss e busca a versão atualizada. Gasta um sinal de invalidação em vez de transmitir o bloco inteiro a todos.

> [!question]- 8. Um cluster é MIMD? Por quê?
> Sim: múltiplos fluxos de instrução sobre múltiplos fluxos de dados. A memória é distribuída — cada nó é um computador completo, comunicação por mensagens (MPI).

> [!question]- 9. Qual o componente crítico de um cluster e por quê?
> O **interconnect** (placa/rede). Latência e largura de banda determinam a escalabilidade de aplicações com passagem de mensagens.

> [!question]- 10. Explique as 3 camadas de Buyya.
> Aplicação (código paralelo), middleware (comunicação, escalonamento global, checkpoint/migração — faz parecer uma máquina), infraestrutura (nós + rede de alta velocidade).

> [!question]- 11. Um processador matricial executa um programa com `if` por elemento? Pode?
> Não é o caso de uso: ele executa as **partes vetoriais** e não inclui processador escalar. Divergência de fluxo (branch por elemento) quebra o modelo SIMD — é o ponto fraco.

> [!question]- 12. Onde entram pipeline e ALUs paralelas na computação vetorial?
> São as duas formas de implementar o hardware vetorial: ALU encadeada em estágios (pipeline) ou várias ALUs operando simultaneamente (paralelas).

> [!question]- 13. Por que adicionar cores não dá speedup linear?
> Lei de Amdahl: a fração serial limita o ganho. Some a isso coerência/sincronização, banda de memória e balanceamento de carga.

> [!question]- 14. Qual a diferença entre SMT e multicore?
> SMT explora **TLP dentro do mesmo core** (threads dividem as unidades funcionais). Multicore tem **cores físicos** com execução realmente simultânea; cada core pode ainda usar SMT.

> [!question]- 15. Por que L1 de instruções não gera problema de coerência?
> Porque é **somente leitura** (código não é reescrito em execução normal); só a L1 de dados tem leitura e escrita, exigindo coerência.

> [!question]- 16. Passive standby × secundário ativo: qual o trade-off?
> Passivo é simples mas caro (nó ocioso). Ativo aproveita o secundário para processar, reduzindo custo, mas aumenta a complexidade.

> [!question]- 17. Discos compartilhados exigem o quê?
> **Lock manager** (gerenciamento de bloqueio), além de RAID/espelhamento para risco de falha de disco.

> [!question]- 18. Se 90% do programa é paralelizável, qual o speedup máximo?
> `1 / (0,1 + 0,9/∞) = 10×`. Por mais cores, o teto é 10×.

> [!question]- 19. Onde a matriz de coerência entra na hierarquia multicore?
> Entre caches privados (L1/L2 por core) e a memória/L3 compartilhada: protocolos mantêm a visão consistente entre os cores.

> [!question]- 20. Desenho: 4 processadores, cada um com memória local, ligados por rede, sem espaço de endereçamento comum. O que é e o que não consegue fazer?
> Cluster (memória distribuída, MIMD). Não tem memória compartilhada por hardware → não há acesso direto à memória de outro nó nem coerência por hardware; comunicação por mensagens e custo de rede.

---

## Conexões
- [[Processamento Paralelo]] — Flynn, SMP, NUMA, clusters (visão base)
- [[Multithreading]] — processo × thread, concorrência × paralelismo, SMT
- [[Coerência de Cache]] — diretório, snooping, write-invalidate, MESI
- [[Clusters]] — 5 métodos de clustering e NUMA
- [[Computacao vetorial]] — SIMD, processador matricial, GPUs
- [[Desempenho do hardware]] — equação, hierarquia de cache, multicore
- [[Superescalares]] · [[Pipeline]] · [[Branch desvio]] — o ILP que antecede tudo isso
- [[Introdução]] — Lei de Amdahl e ciclo de instrução
- [[Conteúdo da prova]] — escopo oficial da avaliação

## Ação
1. Refazer a **tabela de decisão** (seção 7) desenhando cada arquitetura de memória de cabeça.
2. Treinar as 20 perguntas do auto-teste sem olhar; as que falharem voltam para a nota de origem.
3. Resolver os exercícios de dependências (RAW/WAR/WAW) do Stallings, cap. 14.6 e 16.6 — é o ponto que a própria nota de prova marca como fraco.
4. Confirmar com a professora: (a) L1/L2 na hierarquia; (b) se "GPU = E/S" é a formulação esperada na prova.

---

# Referências
- Aulas OAC II: Processamento Paralelo, Processadores Paralelos II, Clusters II, Computação Vetorial
- Patterson & Hennessy — Organização e Projeto de Computadores (RISC-V)
- Stallings — Arquitetura e Organização de Computadores (caps. 14.6, 16.6)
- Buyya (1999) — arquitetura de clusters em 3 camadas
