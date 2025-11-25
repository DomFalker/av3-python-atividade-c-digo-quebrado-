from config.db import conexao
from config.crypit import checar_password_aluno
import time 
def login_aluno(email_aluno: str, senha_aluno: str):
    try:
        con = conexao()
        cursor = con.cursor()
        cursor.execute("SELECT * FROM alunos WHERE email_aluno= %s AND senha_aluno= %s", (email_aluno,))
        aluno = cursor.fetchone()
        
        if aluno and checar_password_aluno(senha_aluno, bytes(email_aluno[3])):
            
            return aluno #fetchone é o que traz uma unica linha de código ou informação por vez
        
        return None
    except Exception as e:
        print(f"{e} este erro ocorreu\n tente novamente")
        time(5)
    finally:
        cursor.close()
        con.close()