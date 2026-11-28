# aqui só de sacanagem

from requests import request

prefix = "http://127.0.0.1:8000"


r = request("GET", prefix+"/midia/genero/todos/quantidade")
print(r)
print(r.content)