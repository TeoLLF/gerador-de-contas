import random

def gerar_contas(operacao, qtd_contas, qtd_numeros):
    contas_geradas = []

    for _ in range(qtd_contas):
        numeros = []
        for _ in range(qtd_numeros):
            n = random.randint(0, 9999)
            numeros.append(str(n))

        conta_texto = f" {operacao} ".join(numeros)
        resultado = eval(conta_texto)

        contas_geradas.append((conta_texto, resultado))

    return contas_geradas
