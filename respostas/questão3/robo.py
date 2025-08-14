import sys
from robo_function import *

def main():
    try:
        try:
            x0 = int(input("Digite a coordenada X inicial do robô: "))
            y0 = int(input("Digite a coordenada Y inicial do robô: "))
        except ValueError:
            print("ERROR: Coordenadas inválidas! Use apenas números inteiros.")
            return
        comandos = input("Digite a sequência de comandos (ex.: UDRLOENW): ").strip().upper()
        if not comandos.isalpha():
            print("ERROR: Sequência de comandos inválida! Use apenas letras U, D, R, L, O, N, E, W.")
            return
        posicao_inicial = (x0, y0)
        try:
            posicao_inicial, movimentos_validos, nova_posicao = movimenta(posicao_inicial, comandos)
        except ValueError as e:
            sys.exit(f"ERROR: {e}")
            return
        try:
            _, quadrante_inicial = quadrante(posicao_inicial)
            _, quadrante_final = quadrante(nova_posicao)
        except ValueError as e:
            sys.exit(f"ERROR: {e}")
            return
        print("\n--- Resultado ---")
        print(f"Posição inicial: {posicao_inicial} ({quadrante_inicial})")
        print(f"Posição final:   {nova_posicao} ({quadrante_final})")
        print(f"Movimentos válidos executados: {len(movimentos_validos)}")
        print(f"Sequência de movimentos válidos: {movimentos_validos if movimentos_validos else '(nenhum)'}")
    except Exception as e:
       sys.exit(f"Um erro inesperado ocorreu: {e}")
    main()
