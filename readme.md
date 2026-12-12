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

#### FastAPI

Para executar o backend, é necessário utilizar o uvicorn. Para isso, siga as instruções abaixo:

1. Ative o ambiente virtual
2. Vá para o diretório `/app/backend/`
3. Execute:
    ```bash
    uvicorn main:app --reload
    ```
E pronto. Para testar, acesse `http://127.0.0.1:8000/status` ou `http://127.0.0.1:8000/` no seu navegador. Se você não ver nenhuma mensagem de erro, está tudo certo!

#### MySQL

É preciso ter um servidor MySQL rodando com a conta `'api'@'localhost'` com senha `'MinhaCobraEFumante'`. 
- No Windows, basta criar o usuário.
- No Linux, execute um dos dois comandos a seguir, dependendo se você usa MySQL ou MariaDB.

    ```bash
    sudo systemctl start mariadb
    sudo systemctl start mysql
    ```

Para criar o usuario, siga os passos:
1. Baixe o [banco da AniLista](https://drive.google.com/file/d/12wiiygvLZ84EcYmIUlnwfJtybZvMfjWT/view?usp=drive_link) e o execute na sua máquina.
2. Crie o usuário da API com o seguinte comando:
    ```sql
    create user 'api'@'localhost' identified by 'MinhaCobraEFumante';
    ```
3. Dê os privilégios necessários para o uso da API
    ```sql
    grant privileges SELECT on Anilista.* to 'api'@'localhost';
    ```

#### Frontend

Para executar o frontend e visualizar a aplicação, siga as instruções a seguir:

1. Vá para o diretório `/app`
2. Execute o comando 
    ```bash
    streamlit run frontend.py
    ```


## Documentação

Além desse `readme.md`, você pode acessar uma documentação automatizada da API em `http://127.0.0.1:8000/docs`.