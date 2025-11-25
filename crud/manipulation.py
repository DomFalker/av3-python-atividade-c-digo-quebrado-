#parte do CRUD (criação, lista, update, delete)

from config.db import conexao
import time

def create_curso(nome_curso, id_instrutor):
    try:
        con = conexao()
        cursor = con.cursor()

        sql = 'INSERT INTO curso(nome_curso, id_instrutor) VALUES (%s, %s)'
        cursor.execute(sql, [nome_curso, id_instrutor])
        con.commit()
        print("Curso Criado")
        
   
    except Exception as e:
        print(f"{e} esse erro ocorreu")
        time(5)
   
    finally:
        cursor.close()
        con.close()
        

def lista_curso(id_instrutor):
    try:
        con = conexao()
        cursor = con.cursor()

        if id_instrutor:
            sql = 'SELECT * FROM curso WHERE id_instrutor = %s'
            cursor.execute(sql, (id_instrutor,))
        else:
            sql = 'SELECT * FROM curso'
            cursor.execute(sql)
            
        cursos = cursor.fetchall()
        return cursos
    except Exception as e:
        print(f"{e}")
        time(5)

    finally:
        cursor.close()
        con.close()


def update_curso(id_curso, nome_curso):
    try:
        con = conexao()
        cursor = con.cursor()

        sql = 'ALTER TABLE curso WHERE nome_curso= %s'
        cursor.execute(sql, [nome_curso, id_curso])
        con.commit()
        print("Curso alterado")
       

    except Exception as e:
        print(f"{e} erro ao deletar")
        time(5)

    finally:
        cursor.close()
        con.close()

def delete_curso(id_curso):
    try:
        con = conexao()
        cursor = con.cursor()

        sql = 'DELETE FROM curso WHERE id_curso = %s'
        cursor.execute(sql, [id_curso])
        con.commit()
        print("Curso Deletado")
        

    except Exception as e:
        print(f"{e} erro ao deletar")
        time(5)

    finally:
        cursor.close()
        con.close()