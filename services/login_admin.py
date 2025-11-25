from config.db import conexao
from config.crypit import checar_password_admin
import time


def login_admin(email_instrutor: str, senha_instrutor: str):
    try:
        con = conexao()
        cursor = con.cursor()
        cursor.execute("SELECT * FROM usuario WHERE email_instrutor = %s AND senha_instrutor = %s", (email_instrutor,))
        admin = cursor.fetchone() 

        if admin and checar_password_admin(senha_instrutor, bytes(email_instrutor[3])):
            return admin  # Retorna o resultado da consulta
    
        return None
    
    except Exception as e:
        print(f"{e} <--- Erro")
        time(5)

    finally:
        cursor.close()
        con.close()