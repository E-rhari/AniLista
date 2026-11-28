# AniLista

Projeto final de Banco de Dados. Escolhemos o tema de animes porque somos pessoas desinteressantes.

## Dependências

### Python

[Instale Python](https://www.python.org/downloads/). Recomendamos que use um ambiente virtual. Para isso, use os seguintes comandos:

1. Criar o ambiente virtual
```bash
python3 -m venv venv
```

2. Ative o ambiente virtual
- Windows
```shell
venv\Scripts\activate.bat
```

- Linux
```bash
source ./venv/bin/activate
```

#### Bibliotecas

Para instalar todas as bibliotecas necessárias para o projeto, execute o comando
```bash
pip install -r requirements.txt
```

## Execução

### Backend

Para executar o backend, é necessário utilizar o uvicorn. Para isso, siga as instruções abaixo:

1. Ative o ambiente virtual
2. Vá para o diretório `/app/backend/`
3. Execute:
```bash
uvicorn main:app --reload
```
E pronto. Para testar, acesse `http://127.0.0.1:8000/status` ou `http://127.0.0.1:8000/` no seu navegador. Se você não ver nenhuma mensagem de erro, está tudo certo!


## Documentação

Além desse `readme.md`, você pode acessar uma documentação automatizada da API em `http://127.0.0.1:8000/docs`.