def estacao_ano(dia, mes):
    if (mes == 3 and dia >= 20) or (mes == 4) or (mes == 5) or (mes == 6 and dia < 21):
        return "Outono"
    elif (mes == 6 and dia >= 21) or (mes == 7) or (mes == 8) or (mes == 9 and dia < 23):
        return "Inverno"
    elif (mes == 9 and dia >= 23) or (mes == 10) or (mes == 11) or (mes == 12 and dia < 21):
        return "Primavera"
    else:
        return "Verão"

# Programa principal
dia = int(input("Digite o dia: "))
mes = int(input("Digite o mês (em número): "))

print("Estação do ano:", estacao_ano(dia, mes))