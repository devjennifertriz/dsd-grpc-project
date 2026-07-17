# Biblioteca gRPC

Um projeto de exemplo de um serviço de gerenciamento de biblioteca implementado com **gRPC** e **Protocol Buffers (protobuf)** em Python.

## 🔧 Setup e Instalação

### 1. Criar um ambiente virtual

```bash
cd grpc-biblioteca
python -m venv venv
# No Windows:
venv\Scripts\activate
```

### 2. Instalar dependências

```bash
pip install -r requirements.txt
```

### 3. Gerar código protobuf (se necessário)

Se modificar `proto/biblioteca.proto`, regenere os arquivos Python:

```bash
python -m grpc_tools.protoc -I proto --python_out=generated --grpc_python_out=generated proto/biblioteca.proto
```

### Terminal 1: Iniciar o Servidor

```bash
python server.py
```

**Saída esperada:**
```
Servidor gRPC da Biblioteca rodando na porta 50051...
```

O servidor ficará aguardando conexões de clientes na porta `50051`.

### Terminal 2: Executar o Cliente

```bash
python cliente.py
```