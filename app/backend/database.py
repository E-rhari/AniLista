from queries import *
from decimal import Decimal
import mysql.connector

def connect_db():
    cnx = mysql.connector.connect(
        host="127.0.0.1",
        port=3306,
        user="api",
        password="MinhaCobraEFumante",
        database="Anilista"
    )
    return cnx

def decimal_to_float(row):
    for key, value in row.items():
        if isinstance(value, Decimal):
            row[key] = float(value)

def query(cnx, command, params=()):
    if(not cnx):
        return -1

    try:
        cur = cnx.cursor(dictionary=True)
        cur.execute(command, params)                #"select id, formato, data_inicio, data_fim, status from midia limit 10")
        result = [] #cur.fetchall()
        while(1):
            row = cur.fetchmany()
            if(not row):
                break

            decimal_to_float(row)
            result.append(row[0])
            print("{0}".format(row[0]))

        print (result)
        return result

    except mysql.connector.Error as err:
        print("Something went wrong: {}".format(err))
        print("U fck up!")
        return []


def close_db(cnx):
    cnx.close()


# placeholder

#def query(sql: str, params: tuple = ()):
#    if sql != createAvaliacaoMidiaQuery(search_id=True):
#        return [{'id': 0, 'tituloIngles': "Bocchi the Rock!", "tituloRomaji": #"Bocchi the Rock!", "avaliacao": 10}, {'id': 1, 'tituloIngles': "K-on!", #"tituloRomaji": "K-on!", "avaliacao": 9}]
#    return {'id': 10, 'tituloIngles': "Bocchi the Rock!", "tituloRomaji": "Bocchi #the Rock!", "avaliacao": 10}





#cnx = connect_db()
#query(cnx, "select id, formato, data_inicio, data_fim, status from midia where status = %s limit %s", ("RELEASING\r",10))
#close_db(cnx)
