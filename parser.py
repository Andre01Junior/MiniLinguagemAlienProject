from afd_movimento import linguagem_movimento
from afd_interacao import linguagem_interacao
from afnd_sons import linguagem_sons
from ap_puzzle import reconhecer_puzzle

def reconhecer_sentenca(sentenca, automato="movimento"):
    palavras = sentenca.strip().upper().split()

    if automato == "movimento":
        return palavras in linguagem_movimento
    elif automato == "interacao":
        return palavras in linguagem_interacao
    elif automato == "sons":
        return palavras in linguagem_sons
    elif automato == "puzzle":
        return reconhecer_puzzle(palavras)
    else:
        return False
