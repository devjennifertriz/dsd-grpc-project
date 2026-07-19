import argparse
import grpc
import generated.biblioteca_pb2 as biblioteca_pb2
import generated.biblioteca_pb2_grpc as biblioteca_pb2_grpc


def biblioteca_mode(stub):
    print(" === Bem-vindo à Biblioteca gRPC! ===")
    try:
        while True:
            print("\nEscolha uma opção:")
            print(" 1) Cadastrar livro")
            print(" 2) Listar livros")
            print(" 3) Buscar livro por ID")
            print(" 4) Sair")
            escolha = input("> ").strip()

            if escolha == "1":
                try:
                    titulo = input("Título: ").strip()
                    autor = input("Autor: ").strip()
                    ano = int(input("Ano: ").strip())
                except ValueError:
                    print("Entrada inválida. Tente novamente.")
                    continue
                livro = biblioteca_pb2.Livro(titulo=titulo, autor=autor, ano=ano)
                resp = stub.CadastrarLivro(livro)
                print(resp.mensagem)

            elif escolha == "2":
                lista = stub.ListarLivros(biblioteca_pb2.Empty())
                if not lista.livros:
                    print("Nenhum livro cadastrado.")
                for livro in lista.livros:
                    print(f"ID: {livro.id}, Título: {livro.titulo}, Autor: {livro.autor}, Ano: {livro.ano}")

            elif escolha == "3":
                try:
                    id_ = int(input("ID do livro: ").strip())
                except ValueError:
                    print("ID inválido.")
                    continue
                try:
                    livro = stub.BuscarLivro(biblioteca_pb2.LivroId(id=id_))
                    if livro.id:
                        print(f"ID: {livro.id}, Título: {livro.titulo}, Autor: {livro.autor}, Ano: {livro.ano}")
                    else:
                        print("Livro não foi encontrado.")
                except grpc.RpcError as e:
                    print(f"Erro do servidor: {e.code()} - {e.details()}")

            elif escolha == "4":
                print("Obrigada por visitar a nossa biblioteca! Volte logo. ")
                break
            else:
                print("Opção inválida.")
    except (KeyboardInterrupt, EOFError):
        print("\nEncerrando cliente.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", default="localhost:50051", help="Endereço do servidor gRPC")
    args = parser.parse_args()

    channel = grpc.insecure_channel(args.host)
    stub = biblioteca_pb2_grpc.BibliotecaServiceStub(channel)

    if args.host == "localhost:50051":
        biblioteca_mode(stub)
    else:
        biblioteca_mode(stub)


if __name__ == "__main__":
    main()