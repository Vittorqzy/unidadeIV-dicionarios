def quadrante(posicaoXY):
    try:
        x, y = posicaoXY
        if x > 0 and y > 0:
            return posicaoXY, "1º quadrante"
        elif x < 0 and y > 0:
            return posicaoXY, "2º quadrante"
        elif x < 0 and y < 0:
            return posicaoXY, "3º quadrante"
        elif x > 0 and y < 0:
            return posicaoXY, "4º quadrante"
        elif x == 0 and y == 0:
            return posicaoXY, "Origem"
        elif x == 0:
            return posicaoXY, "Eixo Y"
        else:
            return posicaoXY, "Eixo X"
    except (TypeError, ValueError):
        raise ValueError("Erro ao determinar o quadrante: coordenadas inválidas.")

def movimenta(posicaoXY, movimentos):
    try:
        x, y = posicaoXY
        if not isinstance(movimentos, str):
            raise ValueError("A sequência de movimentos deve ser uma string.")
        
        movimentos_validos = ""
        for movimento in movimentos:
            if movimento == "U":
                y += 1
            elif movimento == "D":
                y -= 1
            elif movimento == "R":
                x += 1
            elif movimento == "L":
                x -= 1
            elif movimento == "O":
                x -= 1
                y += 1
            elif movimento == "N":
                x += 1
                y += 1
            elif movimento == "E":
                x += 1
                y -= 1
            elif movimento == "W":
                x -= 1
                y -= 1
            else:
                continue
            movimentos_validos += movimento
        return (posicaoXY, movimentos_validos, (x, y))
    except (TypeError, ValueError):
        raise ValueError("ERROR: Erro ao processar os movimentos: entrada inválida.")
