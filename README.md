🛸 Mini Linguagem Alien — AFD, AFND e AP

Reconhecimento de sentenças usando autômatos finitos, não-determinísticos e de pilha

Este projeto implementa uma mini-linguagem fictícia baseada em um “alienígena” que reconhece diferentes tipos de comandos usando quatro modelos formais:

AFD de Movimento

AFD de Interação

AFND de Sons

AP para Puzzle (espelhamento de sequência)

O programa lê sentenças a partir de um arquivo de entrada (testes.txt), verifica se são ACEITAS ou REJEITADAS, e registra tudo em um arquivo de log (log_saida.txt ou .md).
Um arquivo regras.py também gera automaticamente toda a documentação das regras da linguagem.

📁 Estrutura do Projeto
projeto_alien/
│
├── main.py                 # Executa o reconhecimento e gera o log
├── parser_simples.py       # Função central de interpretação e roteamento
│
├── afd_movimento.py        # Autômato Finito Determinístico - Movimento
├── afd_interacao.py        # AFD - Interação
├── afnd_sons.py            # AFND - Sons
├── ap_puzzle.py            # Autômato de Pilha - Puzzle
│
├── regras.py               # Geração e exportação das regras da mini linguagem
├── testes.txt              # Entradas para análise
└── log_saida.txt/.md       # Resultado da execução

▶️ Como Usar

Insira as sentenças a serem testadas no arquivo testes.txt.

Cada linha deve seguir o formato:

automato: TOKEN TOKEN TOKEN


Exemplos:

movimento: INICIAR_FRENTE
interacao: APROXIMAR BOTAO_DE_INTERACAO
sons: MOVIMENTO
puzzle: C B A


Execute o programa:

python main.py


O resultado será salvo automaticamente em:

log_saida.txt (modo padrão)

log_saida.md (caso esteja na versão Markdown)

📌 Exemplos de Sentenças
Movimento (AFD)
Sentença	Resultado
INICIAR_FRENTE	✅ ACEITA
INICIAR_FRENTE INICIAR_CORRIDA PARAR_CORRIDA	✅ ACEITA
INICIAR_FRENTE PARAR_CORRIDA	❌ REJEITADA
Interação (AFD)
Sentença	Resultado
APROXIMAR BOTAO_DE_INTERACAO	✅ ACEITA
INTERACAO_COMPLETA	❌ REJEITADA
Sons (AFND)
Sentença	Resultado
INATIVIDADE	✅ ACEITA
SILENCIO	❌ REJEITADA
Puzzle (Autômato de Pilha)
Sentença	Resultado
C B A	✅ ACEITA (espelho de A B C)
C A B	❌ REJEITADA
📄 Exemplo de Saída (Markdown)
Log de Execução da Mini Linguagem
Data: 2025-11-25 15:40:00

Sentenças analisadas
Sentença	Resultado
movimento: INICIAR_FRENTE	                ACEITO
interacao: APROXIMAR BOTAO_DE_INTERACAO	ACEITO
sons: MOVIMENTO	                            ACEITO
puzzle: C B A	                            ACEITO
puzzle: C A B	                            REJEITADO

📘 Regras da Mini Linguagem

As regras completas são geradas automaticamente por:

python regras.py


Produzindo um relatório contendo:

Estados e transições dos AFDs

Possíveis caminhos válidos do AFND

Sequências esperadas do AP de Puzzle

Documentação da gramática interna

Exemplo (Movimento):

Nº	Sequência válida
1	INICIAR_FRENTE
2	INICIAR_TRAS
…	…

Puzzle:

Sequência alvo: A B C
Sequência esperada (espelho): C B A

👽 Autores

Arthur Gabriel Rodrigues Lopes

André Luiz da Silva Junior

Christian Lindemberg Feu

Daniel de Moura Renda

Gabriela Falcão Penna Campos Abreu

Yago Marquezini Magalhães
