> Nota refinada em: [[Clusters]], [[Computacao vetorial]]

# Clusters II

Clusters de computadores (aglomerados)
- Alto desempenho
- Condição de ilusão de uma máquina única

Características de uma aplicação de clusters:
- Escalabilidade
- Desempenho
- Confiabilidade
- Redundância / Tolerância a defeitos
- Existem trocas entre os 3, trade-offs

Tipos de servidores:

| Método de clustering | Descrição | Benefícios | Limitações |
|----------------------|------------|------------|------------|
| Secundário passivo (passive standby) | Um servidor secundário assume em caso de falha do servidor primário. | Fácil de implementar. | Custo alto porque o servidor secundário está indisponível para outras tarefas de processamento. |
| Secundário ativo | O servidor secundário é usado também para tarefas de processamento. | Custo reduzido porque servidores secundários podem ser usados para processamento. | Complexidade aumentada. |
| Servidores separados | Possuem seus próprios discos. Dados são copiados continuamente do servidor primário para o secundário. | Alta disponibilidade. | Grande sobrecarga de rede e servidores por causa das operações de cópia. |
| Servidores conectados aos discos | Servidores são ligados aos mesmos discos, mas cada servidor possui seus discos. Se um servidor falha, seus discos são assumidos por outro servidor. | Carga de rede e servidores reduzida por causa da eliminação das operações de cópia. | Normalmente requer espelhamento de discos ou tecnologia RAID para compensar o risco da falha de disco. |
| Servidores compartilham discos | Vários servidores compartilham simultaneamente o acesso a discos. | Baixa carga de rede e servidores. Risco reduzido de inatividade causada por falha de disco. | Requer software de gerenciamento de bloqueio. Normalmente usado com tecnologia de espelhamento ou RAID. |

---

Sistemas operacionais nos clusters e arquitetura NUMA (Non-Uniform Memory Access).

Computação vetorial, ponto flutuante, supercomputadores, ALUs com pipeline e ALUs paralelas, evolução para GPUs.
