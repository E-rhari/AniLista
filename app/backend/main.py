"""
Endpoints da API
"""

from fastapi import FastAPI

from schemas import *
from queries import *
import database as db


app = FastAPI()
cnx = db.connect_db()


@app.get("/", tags=['debug'])
async def root():
    return {"mensagem": "Bem-vindo à AniLista!"}

@app.get("/status", tags=['debug'])
async def status():
    return {"mensagem": "Ok"}


@app.get("/midia/avaliacao", tags=['midia', 'ranque'], response_model=list[AvaliacaoMidia])
async def ranqueAvaliacaoMidias():
    """Avaliação média de uma mídia, incluindo os nunca listados"""
    query = createAvaliacaoMidiaQuery(ranque=True)
    rows = db.query(cnx,query)
    return rows

@app.get("/midia/avaliacao/{id_midia}", tags=['midia', 'parametrizado'], response_model=AvaliacaoMidia)
async def avaliacaoMidia(id_midia:int):
    """Avaliação média de uma mídia, incluindo os nunca listados"""
    query = createAvaliacaoMidiaQuery(search_id=True)
    params = (id_midia,)
    rows = db.query(cnx,query, params)
    row = rows[0]
    return row

@app.get("/midia/avaliacao/nome/{tipo}/{nome}", tags=['midia', 'parametrizado', 'ranque'], response_model=list[AvaliacaoMidia])
async def avaliacaoMidiaPorNome(tipo:str, nome:str):
    """Avaliação média de uma mídia, incluindo os nunca listados, buscando pelo nome"""
    query = createAvaliacaoMidiaQuery(search_nome=tipo)
    params = ("%"+nome+"%",)
    rows = db.query(cnx,query, params)
    return rows


# Outra possibilidade, que mistura os dois:
# Eu preferi fazer dois separados pela legibilidade.
# @app.get("/midia/avaliacao/{id_midia}", tags=['midia', 'parametrizado'], response_model=Midia|list[Midia])
# async def avaliacaoMidia(id_midia:int|str):
#     """Avaliação média de uma mídia, incluindo os nunca listados"""
#     params = []
#     if id_midia=="ranque":
#         query = createAvaliacaoMidiaQuery(ranque=True)
#     else:
#         query = createAvaliacaoMidiaQuery(search_id=True)
#         params.append(id_midia)
#     rows = db.query(cnx,query, tuple(params))
#     return rows


@app.get("/midia/popularidade", tags=['midia', 'ranque'], response_model=list[PopularidadeMidia])
async def raquePopularidadeMidias():
    """Ranqueamento das mídias mais populares"""
    query = createPopularidadeMidiaQuery(ranque=True)
    rows = db.query(cnx,query)
    return rows

@app.get("/midia/popularidade/{id_midia}", tags=['midia', 'parametrizado'], response_model=PopularidadeMidia)
async def raquePopularidadeMidias(id_midia:int):
    """Popularidade de uma mídia"""
    query = createPopularidadeMidiaQuery(search_id=True)
    params = (id_midia, )
    rows = db.query(cnx,query, params)
    row = rows[0]
    return row

@app.get("/midia/popularidade/nome/{tipo}/{nome}", tags=['midia', 'parametrizado', 'ranque'], response_model=list[PopularidadeMidia])
async def raquePopularidadeMidiasPorNome(tipo:str, nome:str):
    """Ranqueamento das mídias mais populares por nome"""
    query = createPopularidadeMidiaQuery(search_nome=tipo)
    params = ("%"+nome+"%", )
    rows = db.query(cnx,query, params)
    return rows
    

@app.get("/estudio/popularidade", tags=['midia', 'ranque'], response_model=list[PopularidadeEstudio])
async def ranquePopularidadeEstudio():
    """Ranqueamento dos estúdios mais populares"""
    query = createPopularidadeEstudioQuery(ranque=True)
    rows = db.query(cnx,query)
    return rows

@app.get("/estudio/popularidade/{id_estudio}", tags=['midia', 'parametrizado'], response_model=PopularidadeEstudio)
async def ranquePopularidadeEstudio(id_estudio:int):
    """Ranqueamento dos estúdios mais populares"""
    query = createPopularidadeEstudioQuery(search_id=True)
    params = (id_estudio,)
    rows = db.query(cnx,query, params)
    return rows[0]

@app.get("/estudio/popularidade/nome/{nome}", tags=['midia', 'ranque', 'parametrizado'], response_model=list[PopularidadeEstudio])
async def ranquePopularidadeEstudioPorNome(nome:str):
    """Ranqueamento dos estúdios mais populares por nome"""
    query = createPopularidadeEstudioQuery(search_nome=True)
    params = ("%"+nome+"%",)
    rows = db.query(cnx,query, params)
    return rows


@app.get("/midia/genero/quantidade", tags=['midia', 'genero', 'ranque'], response_model=list[Genero])
async def quantidadePorGenero():
    """Quantidade de mídias por gênero"""
    query = createQuantidadeGeneroQuery(ranque=True)
    rows = db.query(cnx,query)
    return rows

@app.get("/midia/genero/quantidade/{nome_genero}", tags=['midia', 'genero', 'parametrizado'], response_model=list[Genero])
async def quantidadePorGenero(nome_genero:str):
    """Quantidade de mídias por gênero"""
    query = createQuantidadeGeneroQuery(search_genero=True)
    params = (nome_genero,)
    rows = db.query(cnx,query, params)
    return rows


@app.get("/funcionario/{ocupacao}/naoVisto/{id_usuario}", tags=['funcionario', 'parametrizado'], response_model=list[Funcionario])
async def funcionarioNaoVisto(id_usuario:int, ocupacao:str):
    """Encontra todos os funcionario de uma dada ocupação cujo nenhum dos trabalhos está na lista do usuário"""
    query = createFuncionarioNãoVistoQuery(search_id=True)
    params = (ocupacao, id_usuario)
    rows = db.query(cnx,query, params)
    return rows

@app.get("/funcionario/{ocupacao}/naoVisto/nome/{nome}", tags=['funcionario', 'parametrizado'], response_model=list[Funcionario])
async def funcionarioNaoVistoPorNome(nome:str, ocupacao:str):
    """Encontra todos os funcionario de uma dada ocupação cujo nenhum dos trabalhos está na lista do usuário, identificado por nome"""
    query = createFuncionarioNãoVistoQuery(search_nome=True)
    params = (ocupacao, nome)
    rows = db.query(cnx,query, params)
    return rows