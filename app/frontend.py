import streamlit as st
import pandas as pd
import numpy as np
import requests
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
    ### Equipe:  
    Caio Henrique, Cláudio Eduardo, Evandro Rhari e Pedro Binoto 
    ### Ferramentas:  
    Backend: fastapi, sql, ...  
    frontend: streamlit  
    ''')

def Consultas():
    st.markdown('''
    # Consultas no banco de dados
    Nessa página, você pode fazer algumas consultas no nosso banco de dados.
    ''')
    consultas = ["Avaliação média de mídia", 
                 "Mídias mais populares", 
                 "Estúdio mais popular", 
                 "Quantidade de mídias por gênero", 
                 "Funcionário com quem um usuário não interagiu"]
    option = st.selectbox("Basta selecionar a caixa abaixo qual é a desejada e se deseja uma consulta única ou um rank.",consultas)


    # if option == consultas[4]:
    #     with st.form("form_funcionario_user"):
    #         ocupacao = st.text_input("Digite a ocupação do funcionário.")
    #         id_usuario = st.text_input("Digite o id do usuário.")
    #         consultar = st.form_submit_button("Consultar")
    #     if consultar:
    #         resposta = requests.request('GET', prefix+f"/funcionario/{ocupacao}/naoVisto/{id_usuario}")

    #         st.write("Status:", resposta.status_code)
    #         st.write("Conteúdo:", resposta.text)
    #         st.write("Content-Type:", resposta.headers.get("Content-Type"))
    #         dados=resposta.json()
    #         st.write(dados)

def Dados_Brutos():
    st.markdown('''
    # Dados brutos
    Página para fácil acesso dos dados brutos requisitados da anilist usados para a realização do trabalho
    ''')
    data_path = listdir(BASE_DIR + "/data")
    option = st.selectbox("escolha o csv", data_path)
    db = pd.read_csv(BASE_DIR + "/data/" + option)
    st.dataframe(db)

pages = st.navigation([Home, Consultas, Dados_Brutos])
pages.run()