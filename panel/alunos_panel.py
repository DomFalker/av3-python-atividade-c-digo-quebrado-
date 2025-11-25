from config.db import conexao
from services.utilis import limpa
import time

#checar mais tarde
def entrar_curso(id_aluno, id_curso):
    try:
        con = conexao()
        cursor = con.cursor()
        cursor.execute(""" INSERT INTO matricula WHERE aluno.id_aluno AND curso.id_curso """, (id_aluno, id_curso))

    except Exception as e:
        print(f"{e} \n isso ocorreu :( )")
        time(5)

    finally:
        cursor.close()
        con.close()



def aluno_matriculado(id_aluno):   #consulta do banco de dados

    try:
        con = conexao()
        cursor = con.cursor()

        cursor.execute(""" 
        SELECT curso.nome_curso
        FROM matricula
        INNER JOIN curso ON curso.id_curso = matricula.id_curso 
        WHERE matricula.id_aluno = %s """,(id_aluno,))

        cursos = cursor.fetchall()

        return [curso[0]for curso in cursos] if cursos else []
    except Exception as e :
        print(f"{e} esté erro impossibilitou a consulta no banco de dados")
        time(5)
    finally:
        cursor.close()
        con.close()

def page_aluno(logado_aluno):
    limpa()
    while True:
       # chamar uma funcao que retorna o curso do aluno curso_matriculado(logado_aluno)
        try:
            cursos = aluno_matriculado(logado_aluno[0])

            print(f"BEM VINDO {logado_aluno[1]}\n") 

            if cursos:
                print("Cursando Atualmente: ")
                for curso in cursos:
                    print(f"- {curso[1]}")

            else: 
                print("Cursando Nenhuma Curso\n")    

            escolha = input("Digite 'sair' para voltar ao inicios\n 2- Entrar em um novo curso\n")


            if escolha.lower() == 'sair':
                limpa()
                break
            elif escolha.lower() == 2 :
                nome_materia =input("Digite o nome do curso que deseja entrar:  ")
                entrar_curso(logado_aluno, nome_materia)
                
        except Exception as e:
            print(f"{e} <--- Erro detectado\n tente novamente")
            time(5)


def entrar_curso(logado_aluno, nome_materia):
    try:
        con = conexao()
        cursor = con.cursor()

        sql = 'INSERT INTO matricula(id_aluno, nome_curso) VALUES (%s, %s)'
        cursor.execute(sql, (logado_aluno, nome_materia))
        con.commit()

        print("Curso registrado")
        
   
    except Exception as e:
        print(f"{e} esse erro ocorreu")
        time(5)
        
   
    finally:
        cursor.close()
        con.close()
        
        