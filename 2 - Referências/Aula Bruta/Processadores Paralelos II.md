> Nota refinada em: [[Coerência de Cache]], [[Multithreading]], [[Processamento Paralelo]]

> ✏️ **Correções técnicas aplicadas:**
> - SMP e NUMA pertencem a **MIMD** (não MISD) na Taxonomia de Flynn — corrigido em [[Processamento Paralelo]]
> - "Multithreading não é paralelismo de thread" esclarecido: em single-core é concorrência por time-slicing; paralelismo real requer multi-core — detalhado em [[Multithreading]]
> - Protocolos de coerência organizados em **diretório** (centralizado, escala grande) vs **monitoração/snooping** (distribuído, barramento) — detalhado em [[Coerência de Cache]]
> - Escrita com invalidação (write-invalidate) é o modelo padrão (múltiplos leitores, um escritor) — detalhado em [[Coerência de Cache]]
> - Arquitetura de cluster em 3 camadas (Buyya, 1999): aplicação, middleware, infraestrutura — adicionado a [[Processamento Paralelo]]
> - Interconnect de rede é componente crítico para escalabilidade de cluster — adicionado a [[Processamento Paralelo]]

---

# Processadores Paralelos II (Bruta)

## Níveis de paralelismo:
- Processo
- Instrução (Supervisador)
- Thread

## Técnica de caching = Trazer os dados para mais próximo de onde é usado

## Granel gargalo em sistemas com muitos processadores:
- Competição pelo acesso à memória

## Coerência de cache:
- Problema: Muitos cópias do mesmo dado em caches diferentes
- Pool Causa inconsistência de memória
- Especificar - Política de Write-back pode causar diferenças nos caches
- Mais Política Write-Through: Precisa monitorar tráfego Cache-memory
- Atualiza tudo, propaga, será muito tráfego

- A Cura do problema é o que indica a solução.
- Não usar a cache devido o desempenho

## Soluções por Software:

---

## Compilador e SO resolvem o problema
- Detecção de potenciais problemas em tempo de compilação
- Complexidade de projeto vai do hardware para o software
- Decisões por software tendem a ser conservadoras
- Uso ineficiente do cache

### Soluções por hardware:
- Protocolos de coerência de cache
- Tempo de execução!
- Reconhecimento dinâmico de potenciais problemas
- Uso mais eficiente do cache
- Transparente p/ programador e compilador

### Protocolos de diretório:
- Coleta e mantém informações sobre os cópias de dado em cache
- Contador Central: diretório armazenado em memória principal; requisições são verificadas no diretório
- Cria carga Central
- Usuários em sistemas de grande escala, porque geralmente são mais de leitura

### Protocolos de monitoração:
- Cache reconhece que a linha é compartilhada
- Adequado a processadores adeptos ao compartilhamento
- Alimenta diálogo ao compartilhamento
- Destilui responsabilidade de coerência de cache entre os contadores de cache

### Escrita com invalidação:
- Múltiplos leitores, apenas um escrito!
- Quando uma escrita é requisitada, a linha dos demais

---

## Multithreading

Processo: Programa em execução
- Precisa de tempo de CPU e memória
- Recursos
- Unidade de alocação de recursos

Thread: Linha de execução
- Qualquer programa é mono-thread
- Criar nova thread: muito barato
- Threads veem variáveis globais e segmento de código
- Cada thread ganha suas variáveis locais

Fork de processo:
- O processo pai cria um processo filho para processar uma parte menor
- Muito demorado

Multithreading não é paralelismo de thread!
- Ele alterna entre as threads.

---

# Clusters

Surgiram em meados de 1990
- Alternativa a SMP
- Bom desempenho, alta disponibilidade
- Atrativo para aplicações baseadas em servidores
- Melhor relação custo/benefício
- Grupo de computadores completos interconectados
- Sistema distribuído:
  - Camada de aplicação:
    - Onde fica a aplicação
  - Camada de middleware
    - Camada intermediária
  - Camada de infra:
    - Intergigados pela rede

Figura 17.11 Arquitetura de um cluster computacional (Buyya, 1999)

- Placa de rede é extremamente vital!
- O middleware engloba todos os máquinas, processos em todos!
- Trabalham juntos, parecem 1 só!

---