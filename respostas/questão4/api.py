from api_function import *

def main():
    while True:
        print("\n==== Menu ====")
        print("1. Buscar filmes")
        print("2. Exibir histórico de pesquisas")
        print("3. Sair")
        opcao = input("Escolha uma opção: ")
        if opcao == "1":
            titulo = input("Digite o título do filme para buscar: ").strip()
            if titulo:
                filmes = buscarFilmes(titulo)
                exibirTabela(filmes)
                salvarHistorico(filmes, titulo)
        elif opcao == "2":
            exibirHistorico()
        elif opcao == "3":
           print("Saindo...")
           break
        else:
            print("Entrada inválida.")
main()