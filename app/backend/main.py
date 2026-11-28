"""
Endpoints da API
"""

from fastapi import FastAPI

from schemas import *
import database as db


app = FastAPI()


@app.get("/", tags=['debug'])
async def root():
    return {"mensagem": "Bem-vindo à AniLista!"}

@app.get("/status", tags=['debug'])
def status():
    return {"mensagem": "Ok"}


@app.get("/midia/{id_midia}/avaliacao", tags=['midia', 'parametrizado'], response_model=Midia)
def avaliacaoMidia(id_midia:int):
    """Avaliação média de uma mídia, incluindo os nunca listados"""
    query = """ select id, avg(avaliacao) as media
                        from midia
                            left join lista on id=%s
                        group by id;
            """
    params = (id_midia,)
    rows = db.query(query, params)
    return rows


@app.get("/midia/ranque/popularidade", tags=['midia', 'ranque'], response_model=list[Midia])
def raquePopularidadeMidias():
    """Ranqueamento das mídias mais populares"""
    query = """ select ingles, romaji, count(id) as popular
                    from midia
                        join lista on id=lista.id_midia
                        join titulo on id=titulo.id_midia
                    group by id
                    order by popular desc;
            """
    rows = db.query(query)
    return rows
    

@app.get("/estudio/ranque/popularidade", tags=['midia', 'ranque'], response_model=list[Midia])
def ranquePopularidadeEstudio():
    """Ranqueamento dos estúdios mais populares"""
    query = """ select nome, sum(popular) as popular
                    from (select id, count(id) as popular
                            from midia
                                join lista on id=lista.id_midia
                            group by id
                            order by popular desc) as midiaPopular
                        join contrato on id_midia=midiaPopular.id
                        join estudio on id_estudio=estudio.id
                    group by id_estudio
                    order by popular desc;
            """
    rows = db.query(query)
    return rows


@app.get("/midia/genero/todos/quantidade", tags=['midia', 'genero', 'ranque'], response_model=list[Genero])
def quantidadePorGenero():
    """Quantidade de mídias por gênero"""
    query = """select genero, count(id) as quantidade
                    from Midia
                        join Genero on id=id_midia
                    group by genero;
            """
    rows = db.query(query)
    return rows