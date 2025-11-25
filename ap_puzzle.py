# AP - Puzzle de Sequência Espelhada
# Sequência alvo fixa
sequencia_alvo = ["A", "B", "C"]

def reconhecer_puzzle(entrada):
    # Entrada deve ser exatamente o espelho da sequência alvo
    return entrada == list(reversed(sequencia_alvo))

