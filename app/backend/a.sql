select id, ingles, romaji, avg(avaliacao) as avaliacao
    from midia
        left join lista on id=lista.id_midia
        join titulo on id=titulo.id_midia
    group by id
    order by avaliacao desc;

select id, ingles, romaji, avg(avaliacao) as media
    from midia
        left join lista on id=lista.id_midia
        join titulo on id=titulo.id_midia
    where lista.id_midia=%s;

select id, ingles, romaji, avg(avaliacao) as avaliacao from midia left join lista on id=lista.id_midia join titulo on id=titulo.id_midia where ingles like '%K%' 
    group by id


select ingles, romaji, count(id) as popular
    from midia
        join lista on id=lista.id_midia
        join titulo on id=titulo.id_midia
    group by id
    order by popular desc;

select ingles, romaji, count(id) as popular
    from midia
        join lista on id=lista.id_midia
        join titulo on id=titulo.id_midia
    where id=%s;



select nome, sum(popular) as popular
    from (select id, count(id) as popular
            from midia
                join lista on id=lista.id_midia
            group by id
            order by popular desc) as midiaPopular
        join contrato on id_midia=midiaPopular.id
        join estudio on id_estudio=estudio.id
    where id_estudio=%s;

select nome, sum(popular) as popular
    from (select id, count(id) as popular
            from midia
                join lista on id=lista.id_midia
            group by id
            order by popular desc) as midiaPopular
        join contrato on id_midia=midiaPopular.id
        join estudio on id_estudio=estudio.id
    group by id_estudio
    order by popular desc;



select genero, count(id) as quantidade
    from Midia
        join Genero on id=id_midia
    group by genero
    order by quantidade;

select genero, count(id) as quantidade
    from Midia
        join Genero on id=id_midia
    where genero=%s;



select distinct nome
    from funcionario
        join trabalho on funcionario.id=trabalho.id_funcionario
        join ocupacao on funcionario.id=ocupacao.id_funcionario
    where ocupacao=%s
        and id_midia not in (
                select midia.id
                    from midia
                        join lista on midia.id=id_midia
                        join usuario on id_usuario=usuario.id
                    where usuario.id=%s);