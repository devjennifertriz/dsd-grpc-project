import grpc
from concurrent import futures
import generated.biblioteca_pb2 as biblioteca_pb2
import generated.biblioteca_pb2_grpc as biblioteca_pb2_grpc
import logging

livros = [
    biblioteca_pb2.Livro(id=1, titulo="Rádio Silêncio", autor="Alice Oseman", ano=2023),
    biblioteca_pb2.Livro(id=2, titulo="Meu Pé de Laranja Lima", autor="José Mauro Vasconcelos", ano=1968),
    biblioteca_pb2.Livro(id=3, titulo="O amor não é óbvio", autor="Elayne Baeta", ano=2019),
]

class BibliotecaService(biblioteca_pb2_grpc.BibliotecaServiceServicer):
    def CadastrarLivro(self, request, context):
        next_id = 1 if not livros else max(l.id for l in livros) + 1
        novo = biblioteca_pb2.Livro(id=next_id, titulo=request.titulo, autor=request.autor, ano=request.ano)
        livros.append(novo)
        return biblioteca_pb2.Resposta(mensagem=f"Livro cadastrado com sucesso! ID={next_id}")

    def BuscarLivro(self, request, context):
        for livro in livros:
            if livro.id == request.id:
                return livro
        context.set_code(grpc.StatusCode.NOT_FOUND)
        context.set_details("O livro não foi encontrado.")
        return biblioteca_pb2.Livro()

    def ListarLivros(self, request, context):
        return biblioteca_pb2.ListaLivros(livros=livros)
    
def serve(porta="50051"):
    logging.basicConfig(level=logging.INFO)
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    biblioteca_pb2_grpc.add_BibliotecaServiceServicer_to_server(
        BibliotecaService(), server
    )
    server.add_insecure_port(f"0.0.0.0:{porta}")
    server.start()
    print(f"Servidor gRPC da Biblioteca rodando na porta {porta}...")
    server.wait_for_termination()

if __name__ == "__main__":
    serve()