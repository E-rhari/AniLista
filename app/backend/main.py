"""
Endpoints da API
"""

from fastapi import FastAPI

from schemas import *
from queries import *
import database as db


app = FastAPI()


@app.get("/", tags=['debug'])
async def root():
    return {"mensagem": "Bem-vindo à AniLista!"}

@app.get("/status", tags=['debug'])
async def status():
    return {"mensagem": "Ok"}


@app.get("/midia/ranque/avaliacao", tags=['midia', 'ranque'], response_model=list[Midia])
async def ranqueAvaliacaoMidias():
    """Avaliação média de uma mídia, incluindo os nunca listados"""
    query = createAvaliacaoMidiaQuery(ranque=True)
    rows = db.query(query)
    return rows

@app.get("/midia/{id_midia}/avaliacao", tags=['midia', 'parametrizado'], response_model=Midia)
async def avaliacaoMidia(id_midia:int):
    """Avaliação média de uma mídia, incluindo os nunca listados"""
    query = createAvaliacaoMidiaQuery(search_id=True)
    params = (id_midia,)
    rows = db.query(query, params)
    return rows


@app.get("/midia/ranque/popularidade", tags=['midia', 'ranque'], response_model=list[Midia])
async def raquePopularidadeMidias():
    """Ranqueamento das mídias mais populares"""
    query = createPopularidadeMidiaQuery(ranque=True)
    rows = db.query(query)
    return rows

@app.get("/midia/{id_midia}/popularidade", tags=['midia', 'parametrizado'], response_model=list[Midia])
async def raquePopularidadeMidias(id_midia:int):
    """Popularidade de uma mídia"""
    query = createPopularidadeMidiaQuery(search_id=True)
    params = (id_midia, )
    rows = db.query(query, params)
    return rows
    

@app.get("/estudio/ranque/popularidade", tags=['midia', 'ranque'], response_model=list[Midia])
async def ranquePopularidadeEstudio():
    """Ranqueamento dos estúdios mais populares"""
    query = createPopularidadeEstudioQuery(ranque=True)
    rows = db.query(query)
    return rows

@app.get("/estudio/{id_estudio}/popularidade", tags=['midia', 'parametrizado'], response_model=list[Midia])
async def ranquePopularidadeEstudio(id_estudio):
    """Ranqueamento dos estúdios mais populares"""
    query = createPopularidadeEstudioQuery(search_id=True)
    params = (id_estudio,)
    rows = db.query(query, params)
    return rows


@app.get("/midia/genero/ranque/quantidade", tags=['midia', 'genero', 'ranque'], response_model=list[Genero])
async def quantidadePorGenero():
    """Quantidade de mídias por gênero"""
    query = createQuantidadeGeneroQuery(ranque=True)
    rows = db.query(query)
    return rows

@app.get("/midia/genero/{nome_genero}/quantidade", tags=['midia', 'genero', 'parametrizado'], response_model=list[Genero])
async def quantidadePorGenero(nome_genero:str):
    """Quantidade de mídias por gênero"""
    query = createQuantidadeGeneroQuery(search_genero=True)
    params = (nome_genero,)
    rows = db.query(query, params)
    return rows


@app.get("/funcionario/{ocupacao}/naoVisto/{id_usuario}", tags=['funcionario', 'parametrizado'], response_model=Funcionario)
async def funcionarioNaoVisto(id_usuario:int, ocupacao:str):
    query = """ select distinct nome
                    from funcionario
                        join trabalho on funcionario.id=trabalho.id_funcionario
                        join ocupacao on funcionario.id=ocupacao.id_funcionario
                    where ocupacao='Mangaka'
                        and id_midia not in (
                                select midia.id
                                    from midia
                                        join lista on midia.id=id_midia
                                        join usuario on id_usuario=usuario.id
                                    where usuario.id=%s);
            """
    params = (ocupacao, id_usuario)
    rows = db.query(query, params)
    return rows