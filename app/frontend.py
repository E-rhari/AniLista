import streamlit as st
import pandas as pd
import numpy as np
from requests import request
from os import listdir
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
    st.markdown('''
    # Anilista
    O projeto foi desenvolvido a partir do banco de dados da **Anilist** que é baseado no **GraphQL**, uma linguagem de busca orientada ao objeto, ou seja não usa **SQL**. O nosso objetivo foi fazer um recorte deste banco de dados, coletando uma parcela dos dados já armazenados e modelando somente as relações que consideramos importante utilizar. No entanto nosso site utiliza uma API própria para a coleta dos dados usados, que são armazenados localmente na máquina do usuário.
    Tal recorte é possível ver pela modelagem conceitual abaixo:
    ''')
    st.image(image=BASE_DIR + "/Conceitual.png")
    st.markdown('''
        Já aqui está o modelo lógico:
        ''')
    st.image(image=BASE_DIR + "/Logico.png")
    st.markdown('''
    ### Equipe:  
    Caio Henrique, Cláudio Eduardo, Evandro Rhari e Pedro Binoto 
    ### Ferramentas:  
    Backend: fastapi e mysql.connector
    frontend: streamlit e requests
    Estes são os link do banco de dados original: https://anilist.co/home e sua documentação: https://docs.anilist.co/reference/
    ''')

def Consultas():
    st.markdown('''
    # Consultas no banco de dados
    Nessa página, você pode fazer algumas consultas no nosso banco de dados.
    ''')
    tabs = st.tabs(['Avaliação média de mídia', 
            'Mídias mais populares', 
            'Estúdio mais popular', 
            'Quantidade de mídias por gênero',
            'Funcionário com quem um usuário não interagiu'])
    with tabs[0]:
        st.markdown('''
        - Para pesquisar um rank das avaliações médias:
            - Deixe todos os campos em branco
        - Para pesquisar pelo ID:
            - Preencha apenas o campo ID
        - Para pesquisar pelo nome:
            - Preencha o tipo do nome (ingles ou romaji)
            - Preencha o nome da mídia.
        ''')
        with st.form("form_media_midia"):
            id_midia = st.text_input("Digite o ID.")
            tipo_nome = st.text_input("Digite o tipo de nome.")
            nome_midia = st.text_input("Digite o nome da mídia.")
            consultar = st.form_submit_button("Consultar")
        if consultar:
            if id_midia.strip() and nome_midia.strip():
                st.warning("Digite apenas um dos modelos de pesquisa: ID ou nome.")
            elif (tipo_nome.strip() and not nome_midia.strip()) or (not tipo_nome.strip() and nome_midia.strip()):
                st.warning("Para pesquisar pelo nome, deve-se preencher tanto o nome quanto o tipo.")

            else:
                if not id_midia.strip() and not tipo_nome.strip() and not nome_midia.strip():
                    url = prefix + "/midia/avaliacao"
                elif id_midia.strip():
                    url = prefix  + f"/midia/avaliacao/{id_midia}"
                else:
                    url = prefix + f"/midia/avaliacao/nome/{tipo_nome}/{nome_midia}"

                resposta = request('GET', url)
                dados=resposta.json()

                if isinstance(dados, dict):
                    dados = [dados]

                for midia in dados:
                    with st.container(border=True):
                        col1, col2 = st.columns([1, 2])
                        with col1:
                            st.image(midia['imagem'])
                        with col2:
                            ingles = midia['ingles'] or "-"
                            romaji = midia['romaji'] or "-"

                            if tipo_nome.strip().lower() == 'ingles':
                                header = ingles
                                sub = romaji
                            else:
                                header = romaji
                                sub = ingles

                            st.header(header)
                            st.caption(sub)
                            aval = midia['avaliacao']
                            if aval == None:
                                aval = "-"
                            st.header(f"Avaliação média: {aval}")
                
        
    
    
    
    
    with tabs[4]:
        st.markdown('''
        Preencha o campo de ocupação e
        - Para pesquisar pelo ID: 
            - Preencha o campo ID 
        - Para pesquisar pelo nome: 
            - Preencha o campo nome
        - Use apenas um dos dois.
        ''')
        with st.form("form_funcionario_user"):
            ocupacao = st.text_input("Digite a ocupação do funcionário.")
            id_usuario = st.text_input("Digite o ID do usuário.")
            nome_usuario = st.text_input("Digite o nome do usuário.")
            consultar = st.form_submit_button("Consultar")
        if consultar:
            if not ocupacao.strip():
                st.warning("Digite uma ocupação.")

            elif not id_usuario.strip() and not nome_usuario.strip():
                st.warning("Preencha o ID ou o nome para realizar a pesquisa.")

            elif id_usuario.strip() and nome_usuario.strip():
                st.warning("Preencha apenas um dos campos: ID ou nome.")

            else:
                if id_usuario.strip():
                    url = prefix + f"/funcionario/{ocupacao}/naoVisto/{id_usuario}"
                else:
                    url = prefix + f"/funcionario/{ocupacao}/naoVisto/nome/{nome_usuario}"

            resposta = request('GET', url)
            dados=resposta.json()
            for funcionario in dados:
                with st.container(border=True):
                    col1, col2 = st.columns([1, 2])
                    with col1:
                        st.image(funcionario['imagem'])
                    with col2:
                        st.subheader(funcionario['nome'])
                        st.caption(f"ID: {funcionario['id']}")


pages = st.navigation([Home, Consultas])
pages.run()