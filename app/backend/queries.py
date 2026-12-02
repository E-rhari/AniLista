def createAvaliacaoMidiaQuery(ranque:bool=False, search_id:bool=False, search_nome:str=''):
    base =  """select id, ingles, romaji, imagem, descricao, avg(avaliacao) as avaliacao
                    from midia
                        left join lista on id=lista.id_midia
                        join titulo on id=titulo.id_midia"""
    if search_id:
        base += " where id=%s"

    if search_nome in ['ingles', 'romaji']:
        base += f" where {search_nome} like %s"
    
    if ranque or search_nome:
        base += """ group by id
                    order by avaliacao desc"""
    base += ";"
    return base


def createPopularidadeMidiaQuery(ranque:bool=False, search_id:bool=False, search_nome:str=''):
    base = """select id, ingles, romaji, imagem, descricao, count(lista.id_midia) as popularidade
                    from midia
                        left join lista on id=lista.id_midia
                        join titulo on id=titulo.id_midia"""
    if search_id:
        base += " where lista.id_midia=%s"
    if search_nome in ['ingles', 'romaji']:
        base += f" where {search_nome} like %s"
    if ranque or search_nome:
        base += """ group by lista.id_midia
                    order by popularidade desc"""
    base += ";"
    return base


def createPopularidadeEstudioQuery(ranque:bool=False, search_id:bool=False, search_nome:bool=False):
    base = """  select id_estudio as id, nome, sum(popular) as popularidade
                    from (select id, count(id) as popular
                            from midia
                                join lista on id=lista.id_midia
                            group by id
                            order by popular desc) as midiaPopular
                        join contrato on id_midia=midiaPopular.id
                        join estudio on id_estudio=estudio.id"""
    
    if search_id:
        base += " where id_estudio=%s"
    if search_nome:
        base += " where nome like %s"
    if ranque or search_nome:
        base += """ group by id_estudio
                    order by popularidade desc"""
    base += ";"
    return base


def createQuantidadeGeneroQuery(ranque:bool=False, search_genero:bool=False):
    base = """  select genero, count(id) as quantidade
                    from midia
                        join genero on id=id_midia"""
    if search_genero:
        base += " where genero=%s"
    if ranque:
        base += """ group by genero
                    order by quantidade desc"""
    base += ";"
    return base


def createFuncionarioNãoVistoQuery(search_id:bool=False, search_nome:bool=False):
    inner = """ select midia.id
                    from midia
                        join lista on midia.id=id_midia
                        join usuario on id_usuario=usuario.id"""
    if search_id:
        inner += " where usuario.id=%s"
    if search_nome:
        inner += " where usuario.nome = %s"
    
    base = f""" select distinct funcionario.id as id, nome, ocupacao, imagem, descricao
                    from funcionario
                        join trabalho on funcionario.id=trabalho.id_funcionario
                        join ocupacao on funcionario.id=ocupacao.id_funcionario
                    where ocupacao=%s
                        and id_midia not in ({inner})
                    order by nome;"""
    return base