import grpc
import generated.biblioteca_pb2 as biblioteca_pb2
import generated.biblioteca_pb2_grpc as biblioteca_pb2_grpc

def main():
    channel = grpc.insecure_channel('localhost:50051')
    stub = biblioteca_pb2_grpc.BibliotecaServiceStub(channel)

    print("Bem-vindo à Biblioteca gRPC!")
    lista_livros = stub.ListarLivros(biblioteca_pb2.Empty())

    
    print("\n === 1. Cadastrando novos livros... ===")
    livros_para_cadastrar = [
        biblioteca_pb2.Livro(id=1, titulo="Rádio Silêncio", autor="Alice Oseman", ano=2023),
        biblioteca_pb2.Livro(id=2, titulo="Meu Pé de Laranja Lima", autor="José Mauro Vasconcelos", ano=1968),
        biblioteca_pb2.Livro(id=3, titulo="O amor não é óbvio", autor="Elayne Baeta", ano=2019),
    ]

    for livro in livros_para_cadastrar:
        resposta = stub.CadastrarLivro(livro)
        print(f"{livro.id}: {livro.titulo} - {resposta.mensagem}")

    # Exemplo de busca de livro
    livro_id = biblioteca_pb2.LivroId(id=1)
    livro_encontrado = stub.BuscarLivro(livro_id)
    if livro_encontrado.id:
        print(f"Livro encontrado: {livro_encontrado.titulo} por {livro_encontrado.autor}")
    else:
        print("Livro não encontrado.")

    # Exemplo de listagem de livros
    lista_livros = stub.ListarLivros(biblioteca_pb2.Empty())
    for livro in lista_livros.livros:
        print(f"ID: {livro.id}, Título: {livro.titulo}, Autor: {livro.autor}")

    # Tentar buscar livro que não existe
    print("\n=== 5. Tentar buscar livro inexistente (tratamento de erro) ===")
    try:
        stub.BuscarLivro(biblioteca_pb2.LivroId(id=999))
    except grpc.RpcError as erro:
        print(f"  Erro esperado recebido do servidor: {erro.code()} - {erro.details()}")

    print("\n=== 6. Listar acervo final ===")
    resposta = stub.ListarLivros(biblioteca_pb2.Empty())
    for livro in resposta.livros:
        print(f"ID: {livro.id}, Título: {livro.titulo}, Autor: {livro.autor}")

if __name__ == "__main__":
    main()