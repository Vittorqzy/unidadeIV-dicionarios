import sys
from cotacao_function import *

def main():
    try:
        moedas = obterMoedasDisponiveis()
        print("Moedas disponíveis:")
        for simbolo, nome in moedas.items():
            print(f"{simbolo}: {nome}")

        codigoMoeda = input("Digite o código da moeda desejada: ").strip().upper()
        ano = int(input("Digite o ano para obter as cotações: ").strip())

        cotacoes = obterCotacoesMoeda(codigoMoeda, ano)
        mediasMensais = calcularMediasMensais(cotacoes)

        print(f"Médias mensais para a moeda {codigoMoeda} no ano {ano}:")
        for mes, medias in mediasMensais.items():
            print(f"{mes}: Compra = {medias['mediaCompra']}, Venda = {medias['mediaVenda']}")

        salvarMediasEmJson(codigoMoeda, ano, mediasMensais)
    except Exception as erro:
        sys.exit(f"ERROR: {erro}")
main()