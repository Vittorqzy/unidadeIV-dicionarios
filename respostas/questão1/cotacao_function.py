import requests, json
from datetime import datetime

def buscarDados(urlApi: str) -> dict:
    try:
        resposta = requests.get(urlApi)
        resposta.raise_for_status()
        return resposta.json()
    except requests.exceptions.RequestException as erro:
        raise Exception(f"ERROR: Erro na requisição HTTP: {erro}")
    except json.JSONDecodeError as erro:
        raise Exception(f"ERRRO: Erro ao decodificar JSON: {erro}")

def obterMoedasDisponiveis() -> dict:
    urlMoedas = 'https://olinda.bcb.gov.br/olinda/servico/PTAX/versao/v1/odata/Moedas?$top=100&$format=json'
    try:
        dicMoedas = buscarDados(urlMoedas)
        return {
            item['simbolo']: item['nomeFormatado']
            for item in dicMoedas.get('value', [])
            if 'simbolo' in item and 'nomeFormatado' in item
        }
    except Exception as erro:
        raise Exception(f"ERROR: Erro ao obter moedas disponíveis: {erro}")

def obterCotacoesMoeda(codigoMoeda: str, ano: int) -> list:
    dataInicial = f"01-01-{ano}"
    dataFinal = f"12-31-{ano}"
    urlCotacoes = (
        'https://olinda.bcb.gov.br/olinda/servico/PTAX/versao/v1/odata/'
        f'CotacaoMoedaPeriodo(moeda=@moeda,dataInicial=@dataInicial,dataFinalCotacao=@dataFinalCotacao)?'
        f'@moeda=%27{codigoMoeda}%27&@dataInicial=%27{dataInicial}%27&'
        f'@dataFinalCotacao=%27{dataFinal}%27&$format=json'
    )
    try:
        dicCotacoes = buscarDados(urlCotacoes)
        return dicCotacoes.get('value', [])
    except Exception as erro:
        raise Exception(f"ERROR: Erro ao obter cotações para {codigoMoeda} em {ano}: {erro}")

def calcularMediasMensais(dadosCotacoes: list) -> dict:
    if not dadosCotacoes:
        raise ValueError("ERROR: Dados de cotação vazios. Não é possível calcular as médias.")

    nomesMeses = {
        1: "Janeiro", 2: "Fevereiro", 3: "Março", 4: "Abril", 5: "Maio", 6: "Junho",
        7: "Julho", 8: "Agosto", 9: "Setembro", 10: "Outubro", 11: "Novembro", 12: "Dezembro"
    }
    dadosMensais = {}

    for item in dadosCotacoes:
        try:
            dataStr = item.get('dataHoraCotacao')
            if not dataStr:
                continue
            objData = datetime.strptime(dataStr.split(' ')[0], '%Y-%m-%d')
            nomeMes = nomesMeses[objData.month]

            cotacaoCompra = float(item.get('cotacaoCompra', 0))
            cotacaoVenda = float(item.get('cotacaoVenda', 0))

            if nomeMes not in dadosMensais:
                dadosMensais[nomeMes] = {'totalCompra': 0.0, 'totalVenda': 0.0, 'contador': 0}
            dadosMensais[nomeMes]['totalCompra'] += cotacaoCompra
            dadosMensais[nomeMes]['totalVenda'] += cotacaoVenda
            dadosMensais[nomeMes]['contador'] += 1
        except (ValueError, TypeError):
            continue

    return {
        mes: {
            'mediaCompra': round(dados['totalCompra'] / dados['contador'], 3),
            'mediaVenda': round(dados['totalVenda'] / dados['contador'], 3)
        }
        for mes, dados in dadosMensais.items() if dados['contador'] > 0
    }

def exibirMediasMensais(codigoMoeda: str, ano: int):
    try:
        cotacoes = obterCotacoesMoeda(codigoMoeda, ano)
        mediasMensais = calcularMediasMensais(cotacoes)

        print(f"Médias mensais para a moeda {codigoMoeda} no ano {ano}:")
        for mes, medias in mediasMensais.items():
            print(f"{mes}: Compra = {medias['mediaCompra']}, Venda = {medias['mediaVenda']}")
    except Exception as erro:
        raise (f"ERROR: {erro}")

def salvarMediasEmJson(codigoMoeda: str, ano: int, mediasMensais: dict):
    try:
        nomeArquivo = f"medias_cotacoes_{codigoMoeda}_{ano}.json"
        with open(nomeArquivo, 'w', encoding='utf-8') as arquivoJson:
            json.dump(mediasMensais, arquivoJson, ensure_ascii=False, indent=4)

        print(f"Médias mensais salvas no arquivo '{nomeArquivo}'.")
    except Exception as erro:
        raise (f"ERROR: Erro ao salvar médias em arquivo JSON: {erro}")