from config.db import conexao
from config.crypit import criotpgrafar_admin, checar_password_admin
import time

def inserir_admin(nome_instrutor: str, email_instrutor: str, senha_instrutor:str , telefone_instrutor:str ):
    try:
        conn = conexao()
        cursor = conn.cursor()
        senha_instrutor = criotpgrafar_admin()

        cursor.execute(
            "INSERT INTO instrutor(nome_instrutor, email_instrutor, senha_instrutor, telefone_instrutor) VALUES (%s, %s, %s, %s)",
            (nome_instrutor, email_instrutor, senha_instrutor, telefone_instrutor))
        conn.commit()

        return "Sucesso"
    except Exception as e:
        print(f"{e}: erro detectado!")
        time(5)

    finally:
        cursor.close()
        conn.close()
      