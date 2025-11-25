from crud.manipulation import create_curso
from crud.manipulation import lista_curso
from crud.manipulation import delete_curso
from services.utilis import limpa
from config.db import conexao 

def aluno_matriculado(logado_admin):   #consulta do banco de dados do instrutor

    try:
        con = conexao()
        cursor = con.cursor()

        cursor.execute(""" 
        SELECT curso.nome_curso
        FROM matricula
        INNER JOIN curso ON curso.id_curso = matricula.id_curso 
        WHERE matricula.id_instrutor = %s """,(logado_admin,))

        cursos = cursor.fetchall()

        return [curso[0]for curso in cursos] if cursos else []
    except Exception as e :
        print(f"{e} esté erro impossibilitou a consulta no banco de dados")
    finally:
        cursor.close()
        con.close()

def admin_view(logado_admin):
    limpa()
    while True:
        try:
            print(f"Bem vindo {logado_admin[1]}")
            print("Digite uma das opções: 1- Criar curso\n 2- atualizar curso\n 3 - deletar curso\n 4- listar curso\n 5- Deslogar")

            opcao = int(input("Digite aqui sua opção: "))

            if opcao == 1:
                curso = input("digite o nome do curso: ")
                create_curso(nome_curso=curso, id_instrutor=logado_admin[0])
            
            elif opcao == 2:
                print("essa função não existe ainda")

            elif opcao == 3:
                delete = delete_curso()
                print(f"{delete} curso deletado")

            elif opcao == 4:
                cursos = lista_curso(logado_admin)
                print(cursos)

            elif opcao == 5:
                break
            else:
                print("Digite uma opção válida")
        except ValueError:
            print("Erro: Digite apenas números para as opções")