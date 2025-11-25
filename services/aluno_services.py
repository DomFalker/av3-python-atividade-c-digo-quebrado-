from config.db import conexao
from config.crypit import criotpgrafar_user, checar_password_aluno

def inserir_aluno(nome_aluno: str, email_aluno: str, senha_aluno:str , telefone_aluno:str ):
    try:
        conn = conexao()
        cursor = conn.cursor()
        senha_aluno = criotpgrafar_user(senha_aluno);


        cursor.execute(
            "INSERT INTO alunos(nome_aluno, email_aluno, senha_aluno, telefone_aluno) VALUES (%s, %s, %s, %s)",
            (nome_aluno, email_aluno, senha_aluno, telefone_aluno))
        conn.commit()

        return "Sucesso"
    except Exception as e:
        print(f"{e}: erro detectado!")

    finally:
        cursor.close()
        conn.close()
      
