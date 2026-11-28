"""
Modelos Pydantic usados nas respostas da API.
"""

from pydantic import BaseModel
from typing import Optional



class Midia(BaseModel):
    id: int
    tituloIngles: str
    tituloRomaji: str
    avaliacao: float = None
    popularidade: int = None


class Estudio(BaseModel):
    id: int
    nome: str
    popularidade: int = None


class Genero(BaseModel):
    genero: str
    quantidade: int = None


class Funcionario(BaseModel):
    id: str
    nome: str
    ocupacaoes: list[str] = None