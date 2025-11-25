from parser import reconhecer_sentenca
import datetime

entrada = "testes.txt"
saida = "log_saida.txt"

with open(entrada, 'r', encoding='utf-8') as f:
    sentencas = f.readlines()

with open(saida, 'w', encoding='utf-8') as log:
    log.write("===== Log de Execução da Mini Linguagem =====\n")
    log.write(f"Data: {datetime.datetime.now()}\n\n")
    log.write("Sentenças analisadas:\n\n")

    for linha in sentencas:
        linha_limpa = linha.strip()
        if not linha_limpa:
            continue

        try:
            automato, comando = linha_limpa.split(":", 1)
            resultado = "ACEITO" if reconhecer_sentenca(comando.strip(), automato.strip()) else "REJEITADO"
        except ValueError:
            resultado = "REJEITADO"

        print(f"{linha_limpa} => {resultado}")
        log.write(f"{linha_limpa} => {resultado}\n")

print(f"\nLog salvo em {saida}")
