from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

# Definição do modelo de dados [cite: 9, 10, 29]
class Livro(BaseModel):
    titulo: str
    autor: str
    ano: int
    disponivel: bool

# Acervo em memória 
acervo: List[Livro] = []

# 1. Cadastrar livro [cite: 12, 13]
@app.post("/livro")
def cadastrar_livro(livro: Livro):
    acervo.append(livro)
    return {"message": f"O livro {livro.titulo} foi adicionado ao acervo"}

# 2. Listar todos os livros [cite: 14, 15]
@app.get("/livros")
def listar_livros():
    return acervo

# 3. Buscar livro por título [cite: 16, 17, 18]
@app.get("/livro/{titulo}")
def buscar_por_titulo(titulo: str):
    for livro in acervo:
        if livro.titulo.lower() == titulo.lower():
            return livro
    return {"message": "Livro não encontrado"}

# 4. Filtrar por disponibilidade [cite: 19, 20, 25]
@app.get("/livros/filtrar")
def filtrar_disponibilidade(disponivel: bool):
    return [livro for livro in acervo if livro.disponivel == disponivel]

# 5. Endpoint próprio: Deletar livro por título [cite: 26, 27]
@app.delete("/livro/{titulo}")
def remover_livro(titulo: str):
    global acervo
    acervo = [l for l in acervo if l.titulo.lower() != titulo.lower()]
    return {"message": f"Livro '{titulo}' removido com sucesso, se existia."}