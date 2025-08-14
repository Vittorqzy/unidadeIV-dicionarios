import sys
from cartola_function import *

def main():
    try:
        ano = obterAno()
        dicCartola = obterDadosCartola(ano)
        esquema = obterEsquemaTatico()
        selecao = montarSelecao(dicCartola, esquema)
        salvarSelecao(selecao)
    except Exception as erro:
        sys.exit(f"ERROR: {erro}")

def exibirSelecao(selecao):
    print("\nSeleção do Cartola FC:")
    ordemPosicoes = ["goleiro", "zagueiro", "lateral", "meia", "atacante", "tecnico"]
    for posicao in ordemPosicoes:
        for atleta in selecao.values():
            if atleta["posicao_nome"].lower() == posicao:
                print(f"{atleta['posicao_nome']}: {atleta['nome']} ({atleta['apelido']}) - Clube: {atleta['clube']} - Pontuação: {atleta['pontuacao']:.2f}")

main(  )