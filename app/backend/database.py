# placeholder
from queries import *

def query(sql: str, params: tuple = ()):
    if sql != createAvaliacaoMidiaQuery(search_id=True):
        return [{'id': 0, 'tituloIngles': "Bocchi the Rock!", "tituloRomaji": "Bocchi the Rock!", "avaliacao": 10}, {'id': 1, 'tituloIngles': "K-on!", "tituloRomaji": "K-on!", "avaliacao": 9}]
    return {'id': 10, 'tituloIngles': "Bocchi the Rock!", "tituloRomaji": "Bocchi the Rock!", "avaliacao": 10}