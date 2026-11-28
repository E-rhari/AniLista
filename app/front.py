import streamlit as st

st.set_page_config(
    page_title="Aplicação BD",
    layout="wide"
)

st.title("Aplicação para projeto de Banco de Dados")
st.subheader("Anilist")


option = st.selectbox("Selecione a pesquisa a ser feita:",
                      ["Pesquisa 1", "Pesquisa 2", "Pesquisa 3"],
                      index=None)


if option=="Pesquisa 1":
    st.write("Query 1")
elif option=="Pesquisa 2":
    st.write("Query 2")
elif option=="Pesquisa 3":
    st.write("Query 3")