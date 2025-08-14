import requests, json, os

chaveApi = "b223aea6"
urlBase = "http://www.omdbapi.com/"
arquivoHistorico = "historico.json"

def buscarFilmes(titulo):
    try:
        parametros = {"s": titulo, "apikey": chaveApi}
        resposta = requests.get(urlBase, params=parametros)
        resposta.raise_for_status()
        dados = resposta.json()
        
        if dados.get("Response") == "True":
            filmes = []
            for item in dados.get("Search", []):
                idFilme = item.get("imdbID")
                if idFilme:
                    detalhesFilme = obterDetalhesFilme(idFilme)
                    if detalhesFilme:
                        filmes.append(detalhesFilme)
            filmes.sort(key=lambda x: float(x["avaliacaoImdb"]) if x["avaliacaoImdb"] != "Sem nota" else 0, reverse=True)
            return filmes
        else:
            return []
    except requests.exceptions.RequestException as e:
        print(f"ERROR: Falha ao acessar a API: {e}")
        return []

def obterDetalhesFilme(idFilme):
    try:
        parametros = {"i": idFilme, "apikey": chaveApi}
        resposta = requests.get(urlBase, params=parametros)
        resposta.raise_for_status()
        dados = resposta.json()
        
        if dados.get("Response") == "True":
            return {
                "titulo": dados.get("Title"),
                "ano": dados.get("Year"),
                "id": dados.get("imdbID"),
                "avaliacaoImdb": dados.get("imdbRating") if dados.get("imdbRating") != "N/A" else "Sem nota",
                "genero": dados.get("Genre"),
                "diretor": dados.get("Director"),
                "elenco": dados.get("Actors"),
                "sinopse": dados.get("Plot"),
            }
        else:
            return None
    except requests.exceptions.RequestException as e:
        print(f"ERROR: Falha ao acessar a API para obter detalhes do filme: {e}")
        return None

def exibirTabela(filmes):
    if not filmes:
        print("Nenhum filme encontrado.")
        return
    larguraTitulo = max(len(filme.get("titulo", "")) for filme in filmes + [{"titulo": "Título"}]) + 2
    larguraAno = max(len(filme.get("ano", "")) for filme in filmes + [{"ano": "Ano"}]) + 2
    larguraId = max(len(filme.get("id", "")) for filme in filmes + [{"id": "ID"}]) + 2
    larguraNota = max(len(filme.get("avaliacaoImdb", "")) for filme in filmes + [{"avaliacaoImdb": "Nota"}]) + 2
    larguraGenero = max(len(filme.get("genero", "")) for filme in filmes + [{"genero": "Gênero"}]) + 2
    larguraDiretor = max(len(filme.get("diretor", "")) for filme in filmes + [{"diretor": "Diretor"}]) + 2
    print("\nFilmes encontrados:")
    print("-" * (larguraTitulo + larguraAno + larguraId + larguraNota + larguraGenero + larguraDiretor))
    print(
        f"{'Título':<{larguraTitulo}}"
        f"{'Ano':<{larguraAno}}"
        f"{'ID':<{larguraId}}"
        f"{'Nota':<{larguraNota}}"
        f"{'Gênero':<{larguraGenero}}"
        f"{'Diretor':<{larguraDiretor}}"
    )
    print("-" * (larguraTitulo + larguraAno + larguraId + larguraNota + larguraGenero + larguraDiretor))
    for filme in filmes:
        print(
            f"{filme.get('titulo', ''):<{larguraTitulo}}"
            f"{filme.get('ano', ''):<{larguraAno}}"
            f"{filme.get('id', ''):<{larguraId}}"
            f"{filme.get('avaliacaoImdb', ''):<{larguraNota}}"
            f"{filme.get('genero', ''):<{larguraGenero}}"
            f"{filme.get('diretor', ''):<{larguraDiretor}}"
        )
    print("-" * (larguraTitulo + larguraAno + larguraId + larguraNota + larguraGenero + larguraDiretor))

def salvarHistorico(historico, titulo):
    try:
        historicoExistente = carregarHistorico()
        historicoExistente.append({"pesquisa": titulo, "resultados": historico})
        with open(arquivoHistorico, "w", encoding="utf-8") as arquivo:
            json.dump(historicoExistente, arquivo, ensure_ascii=False, indent=4)
    except Exception as e:
        print(f"ERROR: Falha ao salvar o arquivo de histórico: {e}")

def carregarHistorico():
    try:
        if not os.path.exists(arquivoHistorico):
            return []
        with open(arquivoHistorico, "r", encoding="utf-8") as arquivo:
            conteudo = arquivo.read().strip()
            if not conteudo:
                return []
            return json.loads(conteudo)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def exibirHistorico():
    historico = carregarHistorico()
    if not historico:
        print("O histórico está vazio.")
    else:
        print("\nHistórico de Títulos Pesquisados:")
        for i, entrada in enumerate(historico, start=1):
            print(f"{i}. {entrada['pesquisa']}")