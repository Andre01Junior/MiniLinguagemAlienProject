from afd_movimento import linguagem_movimento
from afd_interacao import linguagem_interacao
from afnd_sons import linguagem_sons
from ap_puzzle import sequencia_alvo

def imprimir_tabela(titulo, regras, arquivo):
    print(f"\n===== {titulo} =====")
    arquivo.write(f"\n===== {titulo} =====\n")
    print("{:<5} | {:<50}".format("Nº", "Sequência válida"))
    arquivo.write("{:<5} | {:<50}\n".format("Nº", "Sequência válida"))
    print("-" * 60)
    arquivo.write("-" * 60 + "\n")
    for i, regra in enumerate(regras, start=1):
        linha = "{:<5} | {:<50}".format(i, " ".join(regra))
        print(linha)
        arquivo.write(linha + "\n")

# Arquivo de saída
saida = "regras_saida.txt"

with open(saida, "w", encoding="utf-8") as arquivo:
    print("===== Regras da Mini Linguagem =====")
    arquivo.write("===== Regras da Mini Linguagem =====\n")

    # Movimento
    imprimir_tabela("Movimento (AFD)", linguagem_movimento, arquivo)

    # Interação
    imprimir_tabela("Interação com Objetos (AFD)", linguagem_interacao, arquivo)

    # Sons
    imprimir_tabela("Sons da Nave (AFND)", linguagem_sons, arquivo)

    # Puzzle
    print("\n===== Puzzle de Sequência Espelhada (AP) =====")
    arquivo.write("\n===== Puzzle de Sequência Espelhada (AP) =====\n")
    print("Sequência alvo:     ", " ".join(sequencia_alvo))
    arquivo.write("Sequência alvo:     " + " ".join(sequencia_alvo) + "\n")
    print("Sequência esperada: ", " ".join(reversed(sequencia_alvo)))
    arquivo.write("Sequência esperada: " + " ".join(reversed(sequencia_alvo)) + "\n")

print(f"\nRegras também foram salvas em {saida}")
