> Nota refinada em: [[Computacao vetorial]], [[Desempenho do hardware]]

# Computação Vetorial

- O Caso Comum é escalar, mas existem outros tipos de problemas: Vetoriais
- Processador matricial: Não inclui processador escalar!
- Só executa partes vetoriais dos programas.

## No vetores de registradores os valores ficam contínuos?
R: Sim, ficam contínuos na memória, operações de item a item?

As Unidades Lógico-Aritmética (ALU) trabalham em paralelo via pipeline.

Computação vetorial: aplicações diversas com características vetoriais

A GPU é a otimização da Entrada/Saída, não da computação vetorial.

## Desempenho do Hardware

- Microprocessadores tiveram aumento exponencial
- Multithreading -> alternância entre threads, 1 por vez
- Simultaneous Multithreading -> vários threads ao mesmo tempo
- O melhor é o mais rápido!

---

## Tempo de execução = Número de instruções x CPI x Taxa do relógio

### Mais paralelismo:
- Pipelining
- Superscalar
- Multithreading Simultâneo (SMT)

### Níveis de paralelismo (Potencial)
- Instrução
- Thread
- Processo

## O Compilador e o Sistema Operacional precisam ver os recursos

## Os computadores se tornaram mais complexos
- A lógica de controle foi melhorada, com aumento na área do chip para coordenação

## Na prova: A professora vai dar um esquema simplificado e perguntar qual a máquina e o que ela pode fazer ou não!
[Importante]

## Redundância de vários elementos, registradores, program counters, etc.

## Com o passar do tempo o cache cresceu verticalmente, ganhou mais núcleos

## Organização Multicore

## Cache L2: Mais próximo do processador, mais rápido, mais caro
- Cache L1 só para dados

---

- Leitura e escrita
- Problema de coerência

## Cache L1 só para instruções
- Só de leitura
