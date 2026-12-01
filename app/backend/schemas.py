"""
Modelos Pydantic usados nas respostas da API.
"""

from pydantic import BaseModel
from typing import Optional



class Midia(BaseModel):
    id: int
    ingles: str
    romaji: str
    imagem: str
    descricao: str

class PopularidadeMidia(Midia):
    popularidade: int = 0

class AvaliacaoMidia(Midia):
    avaliacao: Optional[float] = None


class Estudio(BaseModel):
    id: int
    nome: str

class PopularidadeEstudio(Estudio):
    popularidade: int = 0


class Genero(BaseModel):
    genero: str
    quantidade: int = 0


class Funcionario(BaseModel):
    id: int
    nome: str
    ocupacao: list[str]|str = None
    imagem: str
    descricao: str
