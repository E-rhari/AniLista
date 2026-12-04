import streamlit as st
import pandas as pd
import numpy as np
import plotly_express as px
from requests import request
from pathlib import Path

BASE_DIR = str(Path(__file__).resolve().parent.parent)
prefix = "http://127.0.0.1:8000"
st.set_page_config(
    page_title="Anilist",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'About': "#Aplicação web feito por estudantes para a realização do trabalho de BD"
    }
)

def Home():
    tabs = st.tabs(['Introdução', 
            'Modelo Conceitual', 
            'Modelo Lógico'])
    with tabs[0]:
        st.header("AniLista")
        st.image(image=BASE_DIR+"/app/imgs/banner.png",
                    width="stretch")
        st.markdown("## Descrição")
        cols = st.columns([7,2])
        with cols[0]:
            st.write("O projeto foi desenvolvido a partir do banco de dados da **Anilist** que é baseado no **GraphQL**, uma linguagem de busca orientada à grafo, ou seja não usa **SQL**. O nosso objetivo foi fazer um recorte deste banco de dados, coletando uma parcela dos dados já armazenados e modelando somente as relações que consideramos importante utilizar.")
        with cols[1]:
            anilist, graphql = st.columns(2)
            with anilist:
                st.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSkWogY4eqeGObEl13WR4stfTgI5EXegD0Ar9sKMUQciw&s=10", width=100, caption= "Anilist")
            with graphql:
                st.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQEss89SbhYiX-ZNqoRq6DT15Rc9xzPAdwxqzaMJsUkoA&s=10", width=100, caption= "Graphql")
        

        # with cols[0]:
        st.markdown("### Ferramentas")
        backendCol, frontendCol = st.columns(2, vertical_alignment="center")
        with backendCol:
            st.markdown("#### Backend")
            fastapi, mysql = st.columns(2, vertical_alignment="center")
            with fastapi:
                st.markdown(" ##### FastAPI")
                st.image("https://www.jetbrains.com/guide/assets/fastapi-6837327b.svg", width=100, caption= "FastAPI")
            with mysql:
                st.markdown(" ##### mysql.connector") 
                st.image("https://mysqlconnector.net/img/icons/android-icon-192x192.png", width=100, caption= "mysql.connector")
        with frontendCol:
            st.markdown("#### Frontend")
            streamlit, req = st.columns(2, vertical_alignment="center")
            with streamlit:
                st.markdown(" ##### Streamlit") 
                st.image("https://images.seeklogo.com/logo-png/44/2/streamlit-logo-png_seeklogo-441815.png", width=100, caption= "Streamlit")
            with req:
                st.markdown(" ##### Requests") 
                st.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRDYc9_MMZZ3bibB59bvjrF-NuKdSOgyr49MxHeyAyLqAr-zohUroMMVEDK&s=10", width=100, caption= "Requests")

        #     frontend: streamlit e requests   
        #     ### Links:
        #     Estes são os link do banco de dados original: https://anilist.co/home e sua documentação: https://docs.anilist.co/reference/
        # ''')

        st.markdown('''
        ### Equipe:  
        Caio Henrique, Cláudio Eduardo, Evandro Rhari e Pedro Binoto 
        ''')
    with tabs[1]:
        st.title("Modelo Conceitual")
        st.image(image=BASE_DIR + "/app/imgs/Conceitual.png")
    with tabs[2]:
        st.title("Modelo Lógico")
        st.image(image=BASE_DIR + "/app/imgs/Logico.png")

def Pesquisa():
    st.markdown('''
    # Pesquisa
    Nessa página, você pode fazer algumas pesquisas.
    ''')
    tabs = st.tabs(['Avaliação média de mídia', 
            'Mídias mais populares', 
            'Estúdio mais popular', 
            'Quantidade de mídias por gênero',
            'Funcionário com quem um usuário não interagiu'])
    with tabs[0]:
        queryMidia("avaliacao")
                
    with tabs[1]:
        queryMidia("popularidade")
        

    with tabs[2]:
        tipo_pesquisa = st.selectbox("Diga o tipo de pesquisa a ser feita: ", ["Nome do Estúdio", "ID"])
        url = prefix + "/estudio/popularidade"
        with st.form("form_popular_estudio"):
            if tipo_pesquisa == "Nome do Estúdio":
                nome_estudio = st.text_input("Digite o nome do estúdio: ")
            elif tipo_pesquisa == "ID":
                id_estudio = st.text_input("Digite o ID do estúdio: ")
            consultar = st.form_submit_button("Consultar")
        if consultar:
            if tipo_pesquisa == "ID" and not id_estudio.strip():
                st.warning("Preencha o ID do estúdio para pesquisar.")
            else:
                if tipo_pesquisa == "ID":
                    url = prefix + f"/estudio/popularidade/{id_estudio}"
                elif tipo_pesquisa == "Nome do Estúdio" and nome_estudio.strip():
                    url = prefix + f"/estudio/popularidade/nome/{nome_estudio}"
                else:
                    url = prefix + "/estudio/popularidade"
        resposta = request('GET', url)
        dados=resposta.json()

        if isinstance(dados, dict):
            dados = [dados]
        for estudio in dados:
            with st.container(border=True):
                st.header(estudio['nome'])
                st.header(estudio['popularidade'])
                
                

    with tabs[3]:
        with st.container(border=True):
            col1, col2 = st.columns(2)
            with col1:
                df = criaGraficoGenero()

            with col2:
                with st.form("form_genero"):
                    genero=st.selectbox("Escolha o gênero a ser pesquisado: ", df['genero'])
                    consultar = st.form_submit_button("Consultar")
                if consultar:
                    url = prefix + f"/midia/genero/quantidade/{genero}"
                    resposta = request('GET', url)
                    dados=resposta.json()
                    if isinstance(dados, dict):
                        dados=[dados]
                    for generos in dados:
                        st.markdown(f'<p style="font-size: 50px;">{generos['genero']} - {generos['quantidade']}</p>', unsafe_allow_html=True)
                        
    
    
    with tabs[4]:
        tipo_pesquisa = st.selectbox("Diga o tipo de pesquisa a ser feita: ", ["Nome do Usuário", "ID"])
        with st.form("form_funcionario_user"):
            ocupacao = st.text_input("Digite a ocupação do funcionário.")
            if tipo_pesquisa == "ID":
                id_usuario = st.text_input("Digite o ID do usuário.")
            elif tipo_pesquisa == "Nome do Usuário":
                nome_usuario = st.text_input("Digite o nome do usuário.")
            consultar = st.form_submit_button("Consultar")
        if consultar:
            if not ocupacao.strip():
                st.warning("Digite uma ocupação.")

            elif tipo_pesquisa == "ID" and not id_usuario.strip():
                st.warning("Preencha o ID para realizar a pesquisa.")

            elif tipo_pesquisa == "Nome do Usuário" and not nome_usuario.strip():
                st.warning("Preencha o nome para realizar a pesquisa.")

            else:
                if tipo_pesquisa == "ID":
                    url = prefix + f"/funcionario/{ocupacao}/naoVisto/{id_usuario}"
                else:
                    url = prefix + f"/funcionario/{ocupacao}/naoVisto/nome/{nome_usuario}"

            resposta = request('GET', url)
            dados=resposta.json()
            for funcionario in dados:
                with st.container(border=True):
                    col1, col2 = st.columns([1, 2], vertical_alignment="center")
                    with col1:
                        st.image(funcionario['imagem'])
                    with col2:
                        st.subheader(funcionario['nome'])
                        st.markdown(funcionario['descricao'], unsafe_allow_html=True)

def queryMidia(tipo:str):
    tipo_pesquisa = st.selectbox("Selecione a forma de pesquisa: ", ["Nome da Mídia", "ID"], key=f"select_pesquisa_{tipo}")
    url = prefix + f"/midia/{tipo}"
    tipo_titulo = "romaji"
    with st.form(f"form_{tipo}_midia"):
        if tipo_pesquisa == "Nome da Mídia":
            col1, col2 = st.columns([1, 4])
            with col1:
                tipo_titulo = st.selectbox("Selecione o tipo de título: ", ["romaji", "ingles"], key=f"select_titulo_{tipo}")
            with col2:
                nome_midia = st.text_input("Digite o nome da mídia.")
                
        elif tipo_pesquisa == "ID":
            id_midia = st.text_input("Digite o ID.")
                
        consultar = st.form_submit_button("Consultar")
    if consultar:
        if tipo_pesquisa == "ID" and not id_midia.strip():
            st.warning("Digite o ID para pesquisar.")
    
        else:
            if tipo_pesquisa == "Nome da Mídia" and not nome_midia.strip():
                url = prefix + f"/midia/{tipo}"
            elif tipo_pesquisa == "ID":
                url = prefix  + f"/midia/{tipo}/{id_midia}"
                tipo_titulo = "romaji"
            else:
                url = prefix + f"/midia/{tipo}/nome/{tipo_titulo}/{nome_midia}"
    
    resposta = request('GET', url)
    dados=resposta.json()
    
    if isinstance(dados, dict):
        dados = [dados]
    for midia in dados:
        with st.container(border=True):
            col1, col2 = st.columns([1, 2], vertical_alignment="center")
            with col1:
                st.image(midia['imagem'])
            with col2:
                ingles = midia['ingles'] or "-"
                romaji = midia['romaji'] or "-"
    
                if tipo_titulo == "ingles":
                    header = ingles
                    sub = romaji
                else:
                    header = romaji
                    sub = ingles
    
                st.header(header)
                st.caption(sub)
                st.markdown(midia['descricao'], unsafe_allow_html=True)
                if tipo == "avaliacao":
                    aval = midia['avaliacao']
                    if aval == None:
                        st.header("-")
                    else:
                        aval = float(aval)
                        st.header(f"{aval:.2f}/100.00")
                elif tipo == "popularidade":
                    st.header(f"{midia['popularidade']}")

@st.cache_data
def criaGraficoGenero():
    df = pd.read_json(prefix + "/midia/genero/quantidade")
    grafico = px.pie(df, values="quantidade", names="genero", title="Quantidade de Mídias por Gênero")
    st.plotly_chart(grafico, width="stretch")
    return df


pages = st.navigation([Home, Pesquisa])
pages.run()