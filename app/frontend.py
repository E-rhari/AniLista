import streamlit as st
import pandas as pd
import numpy as np
from os import listdir
from pathlib import Path

BASE_DIR = str(Path(__file__).resolve().parent.parent)

st.set_page_config(
    page_title="Anilist",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'About': "#Aplicação web feito por estudantes para a realização do trabalho de BD"
    }
)

def home():
    st.markdown('''
    # Anilista  
    ### Equipe:  
    Caio Henrique, Cláudio Eduardo, Evandro Rhari e Pedro Binoto 
    ### Ferramentas:  
    Backend: fastapi, sql, ...  
    frontend: streamlit  
    ''')

def Dados_Brutos():
    st.markdown('''
    # Dados brutos
    página para fácil acesso dos dados brutos requisitados da anilist usados para a realização do trabalho
    ''')
    data_path = listdir(BASE_DIR + "/data")
    option = st.selectbox("escolha o csv", data_path)
    db = pd.read_csv(BASE_DIR + "/data/" + option)
    st.dataframe(db)

pages = st.navigation([home, Dados_Brutos])
pages.run()