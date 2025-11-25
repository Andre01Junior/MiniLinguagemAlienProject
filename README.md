projeto_alien/
│
├── main.py              # Executa o reconhecimento e gera o log
├── parser_simples.py    # Função central de reconhecimento
├── afd_movimento.py     # Autômato Finito Determinístico - Movimento
├── afd_interacao.py     # Autômato Finito Determinístico - Interação
├── afnd_sons.py         # Autômato Finito Não Determinístico - Sons
├── ap_puzzle.py         # Autômato de Pilha - Puzzle
├── regras.py            # Relatório das regras da linguagem
├── testes.txt           # Arquivo de entrada com sentenças
└── log_saida.txt / .md  # Arquivo de saída com resultados

Funcionamento
O arquivo testes.txt contém as sentenças a serem analisadas.

Cada linha deve indicar o autômato e a sequência de tokens, no formato:
automato: TOKEN TOKEN TOKEN

Exemplos:

movimento: INICIAR_FRENTE
interacao: APROXIMAR BOTAO_DE_INTERACAO
sons: MOVIMENTO
puzzle: C B A

O main.py lê esse arquivo, verifica se cada sentença é ACEITA ou REJEITADA e gera um log (log_saida.txt ou log_saida.md).

O regras.py imprime e exporta todas as regras válidas da mini-linguagem, funcionando como documentação.

Exemplos de Sentenças
Movimento (AFD)
✅ INICIAR_FRENTE

✅ INICIAR_FRENTE INICIAR_CORRIDA PARAR_CORRIDA

❌ INICIAR_FRENTE PARAR_CORRIDA

Interação (AFD)
✅ APROXIMAR BOTAO_DE_INTERACAO

❌ INTERACAO_COMPLETA

Sons (AFND)
✅ INATIVIDADE

❌ SILENCIO

Puzzle (AP)
✅ C B A (espelho da sequência alvo A B C)

❌ C A B

Como Executar
No terminal (Prompt de Comando, PowerShell ou VS Code Terminal):

python main.py
O programa usa automaticamente o arquivo testes.txt como entrada.

O resultado será salvo em log_saida.txt (ou log_saida.md, se estiver na versão Markdown).

Saída Esperada (exemplo em Markdown)

# Log de Execução da Mini Linguagem

**Data:** 2025-11-25 15:40:00

## Sentenças analisadas

| Sentença | Resultado |
|----------|-----------|
| movimento: INICIAR_FRENTE | ACEITO |
| interacao: APROXIMAR BOTAO_DE_INTERACAO | ACEITO |
| sons: MOVIMENTO | ACEITO |
| puzzle: C B A | ACEITO |
| puzzle: C A B | REJEITADO |

## Regras da Mini Linguagem

### Movimento (AFD)
| Nº | Sequência válida |
|----|------------------|
| 1 | INICIAR_FRENTE |
| 2 | INICIAR_TRAS |
...

### Puzzle de Sequência Espelhada (AP)
- **Sequência alvo:** A B C  
- **Sequência esperada (espelho):** C B A

- Autores
Arthur Gabriel Rodrigues Lopes

André Luiz da Silva Junior

Christian Lindemberg Feu

Daniel de Moura Renda

Gabriela Falcão Penna Campos Abreu

Yago Marquezini Magalhães
