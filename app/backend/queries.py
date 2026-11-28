
def createAvaliacaoMidiaQuery(ranque:bool=False, search_id:bool=False):
    base =  """select id, ingles, romaji, avg(avaliacao) as media
                    from midia
                        left join lista on id=lista.id_midia
                        join titulo on id=titulo.id_midia"""
    if search_id:
        base += " where id_midia=%s"
    
    if ranque:
        base += """ group by id
                    order by media desc"""
    base += ";"
    return base


def createPopularidadeMidiaQuery(ranque:bool=False, search_id:bool=False):
    base = """select ingles, romaji, count(id) as popular
                    from midia
                        join lista on id=lista.id_midia
                        join titulo on id=titulo.id_midia"""
    if search_id:
        base += " where lista.id_midia=%s"
    if ranque:
        base += """ group by lista.id_midia
                    order by popular desc"""
    base += ";"
    return base


def createPopularidadeEstudioQuery(ranque:bool=False, search_id:bool=False):
    base = """  select nome, sum(popular) as popular
                    from (select id, count(id) as popular
                            from midia
                                join lista on id=lista.id_midia
                            group by id
                            order by popular desc) as midiaPopular
                        join contrato on id_midia=midiaPopular.id
                        join estudio on id_estudio=estudio.id"""
    
    if search_id:
        base += " where id_estudio=%s"
    if ranque:
        base += """ group by id_estudio
                    order by popular desc"""
    base += ";"
    return base


def createQuantidadeGeneroQuery(ranque:bool=False, search_genero:bool=False):
    base = """  select genero, count(id) as quantidade
                    from Midia
                        join Genero on id=id_midia"""
    if search_genero:
        base += " where genero=%s"
    if ranque:
        base += """ group by genero
                    order by quantidade"""
    base += ";"
    return base
