import requests, os,sys, json
from datetime import datetime

def obterAno():
    anoAtual = datetime.now().year
    while True:
        try:
            ano = int(input(f"Informe o ano desejado (de 2021 até {anoAtual}): "))
            if ano > anoAtual:
                raise ValueError("O ano informado não pode ser superior ao ano atual.")
            elif ano < 2021:
                raise ValueError("O ano informado é muito antigo. Tente novamente.")
            else:
                return ano
        except ValueError as e:
            sys.exit(f"ERROR: {e}. Por favor, informe um ano válido.")

def carregarDadosCartola(arquivo):
    try:
        with open(arquivo, "r", encoding="utf-8") as arqEntrada:
            conteudo = arqEntrada.read()
            conteudo = conteudo.replace("null", "None")
            return eval(conteudo)
    except FileNotFoundError:
        raise FileNotFoundError(f'ERRO: Arquivo "{arquivo}" não existe...')
    except Exception as erro:
        raise Exception(f'ERROR: {erro}...')

def obterDadosCartola(ano):
    anoAtual = datetime.now().year
    if ano == anoAtual:
        try:
            url_cartola = 'https://api.cartolafc.globo.com/atletas/mercado'
            response = requests.get(url_cartola)
            response.raise_for_status()
            conteudo = response.text
            conteudo = conteudo.replace("null", "None") 
            return eval(conteudo)
        except requests.RequestException as e:
            raise requests.RequestException(f"Erro ao requisitar os dados do CartolaFC: {e}")
    else:
        arquivo = os.path.join(os.path.dirname(__file__), f'cartola_fc_{ano}.json')
        return carregarDadosCartola(arquivo)


def obterEsquemaTatico():
    esquemas_validos = ["3-4-3", "3-5-2", "4-3-3", "4-4-2", "4-5-1", "5-3-2", "5-4-1"]
    while True:
        esquema = input(f"Informe o esquema tático desejado ({', '.join(esquemas_validos)}): ")
        if esquema in esquemas_validos:
            return esquema
        else:
            print("Esquema tático inválido. Tente novamente.")

def montarSelecao(dicCartola, esquema):
    if "atletas" not in dicCartola or not dicCartola["atletas"]:
        raise ValueError("Nenhum atleta encontrado nos dados.")

    posicoesEsquema = {
        "3-4-3": {"zagueiro": 3, "lateral": 0, "meia": 4, "atacante": 3},
        "3-5-2": {"zagueiro": 3, "lateral": 0, "meia": 5, "atacante": 2},
        "4-3-3": {"zagueiro": 2, "lateral": 2, "meia": 3, "atacante": 3},
        "4-4-2": {"zagueiro": 2, "lateral": 2, "meia": 4, "atacante": 2},
        "4-5-1": {"zagueiro": 2, "lateral": 2, "meia": 5, "atacante": 1},
        "5-3-2": {"zagueiro": 3, "lateral": 2, "meia": 3, "atacante": 2},
        "5-4-1": {"zagueiro": 3, "lateral": 2, "meia": 4, "atacante": 1},
    }

    selecao = {"goleiro": 1, "tecnico": 1, **posicoesEsquema[esquema]}
    atletasSelecionados = {}

    posicoes = dicCartola.get("posicoes", {})
    mapaPosicoes = {int(k): v["nome"].lower() for k, v in posicoes.items()}

    if not mapaPosicoes:
                raise RuntimeError("Não foi possível mapear as posições. Verifique os dados do Cartola FC.")

    for posicao_nome, quantidade in selecao.items():
        atletas = [
            atleta for atleta in dicCartola["atletas"]
            if mapaPosicoes.get(atleta["posicao_id"], "") == posicao_nome
        ]

        if not atletas:
            print(f"Aviso: Nenhum atleta encontrado para a posição '{posicao_nome}'.")
            continue

        atletas.sort(key=lambda x: x.get("media_num", 0) * x.get("jogos_num", 0), reverse=True)
        for atleta in atletas[:quantidade]:
            foto = atleta["foto"].replace("_FORMATO_", "_220x220_").replace("_FORMATO", "_220x220")
            atletasSelecionados[atleta["atleta_id"]] = {
                "id": atleta["atleta_id"],
                "nome": atleta["nome"],
                "apelido": atleta["apelido"],
                "foto": foto,
                "clube": atleta["clube_id"],
                "posicao_id": atleta["posicao_id"],
                "posicao_nome": mapaPosicoes.get(atleta["posicao_id"], "Desconhecido"),
                "pontuacao": round(atleta.get("media_num", 0) * atleta.get("jogos_num", 0), 2),
            }

    tecnicoId = None
    for posId, nomePosicao in mapaPosicoes.items():
        if nomePosicao == "técnico":
            tecnicoId = posId
            break

    if tecnicoId is not None:
        tecnicos = [
            atleta for atleta in dicCartola["atletas"]
            if atleta["posicao_id"] == tecnicoId
        ]

        if tecnicos:
            tecnicos.sort(key=lambda x: x.get("media_num", 0) * x.get("jogos_num", 0), reverse=True)
            melhorTecnico = tecnicos[0]
            foto = melhorTecnico["foto"].replace("_FORMATO_", "_220x220_").replace("_FORMATO", "_220x220")
            atletasSelecionados[melhorTecnico["atleta_id"]] = {
                "id": melhorTecnico["atleta_id"],
                "nome": melhorTecnico["nome"],
                "apelido": melhorTecnico["apelido"],
                "foto": foto,
                "clube": melhorTecnico["clube_id"],
                "posicao_id": melhorTecnico["posicao_id"],
                "posicao_nome": "técnico",
                "pontuacao": round(melhorTecnico.get("media_num", 0) * melhorTecnico.get("jogos_num", 0), 2),
            }
        else:
            print("Aviso: Nenhum técnico encontrado nos dados.")
    else:
        print("Aviso: Nenhuma posição 'técnico' encontrada nos dados.")

    if not atletasSelecionados:
        raise RuntimeError("Não foi possível montar a seleção. Verifique os dados dos atletas.")
    return atletasSelecionados

def salvarSelecao(selecao):
    try:
        nomeArquivo = "selecao_cartola.json"
        with open(nomeArquivo, "w", encoding="utf-8") as arqSaida:
            json.dump(selecao, arqSaida, ensure_ascii=False, indent=4)

        print(f"\nSeleção salva com sucesso em '{nomeArquivo}'.")
    except Exception as e:
        raise Exception(f"ERRO: {e}")


