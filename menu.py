from leitura import ler

dados = ler()

racas = list(dados.keys())

for i, raca in enumerate(racas, start=1):
    print(f"{i} - {raca}")

opcao = int(input("Escolha uma raça: "))

raca_escolhida = racas[opcao - 1]

def valorbanho():
    valor1 = 1 + (dados[raca_escolhida] * 0.01)
    valor2 = dados[raca_escolhida] * 2.5
    ValorFinal = (valor1 * valor2)
    print(ValorFinal)