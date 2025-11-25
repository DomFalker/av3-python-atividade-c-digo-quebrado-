from config.db import conexao
from services.aluno_services import inserir_aluno
from services.login_user import login_aluno
from services.instrutor_services import inserir_admin
from services.login_admin import login_admin
from panel.alunos_panel import page_aluno
from panel.admin_panel import admin_view
import getpass
from services.utilis import limpa
import time

logado_aluno = None

conn = conexao() #chama a função
cursor = conn.cursor() # cria o cursor

# cur.fetchall seleciona tudo da tabela alunos

#cur.execute faz a ação no dbevear

#alunos vêem qual curso estão e o que concluiram

#instrutores criam, deletam e veem quais cursos existentes e somente eles podem ver a opção de cadastrar novo amin

while True:
    limpa()
    print("==== Hostrom Cursos / Painel do Instrutor ====")
    
    try:
        escolha = int(input("\nDigite entre as opções \n 1- cadastras novo aluno \n 2- login de alunos \n 3- cadastrar admin\n 4- login admin\n 5- sair\n "))
        

        match escolha:
        
            case a if escolha ==  1: #aluno cadastro
                limpa()
                try:    
                    nome_aluno= input("DIGITE SEU NOME COMPLETO: ")

                    email_aluno= input("DIGITE O SEU EMAIL: ")

                    senha_aluno= getpass.getpass("DIGITE SUA SENHA: ")

                    telefone_aluno = input("DIGITE O SEU TELEFONE DE CONTATO: ")

                    inserir_aluno(nome_aluno, email_aluno, senha_aluno, telefone_aluno)
                    print("Aluno Cadastrado")


                except Exception as f:
                    print(f"{f} <---- esse erro ocorreu")
                    time(5)

            case b if escolha ==  2: #login aluno
                limpa()
                try:
                    email_aluno = input("Digite o seu email: ")

                    senha_aluno = getpass.getpass("Digite a sua senha: ")

                    logado_aluno = login_aluno(email_aluno, senha_aluno)   

                    if logado_aluno:
                        page_aluno(logado_aluno)
                    else:
                        print("Login não foi possivel\n")
                except Exception as b:
                    print(f"{b} <---- este erro ocorreu")
                    time(5)

            case c if escolha == 3: #admin cadastro
                limpa()
                try:
                    nome_instrutor= input("DIGITE SEU NOME COMPLETO: ")

                    email_instrutor= input("DIGITE O SEU EMAIL: ")

                    senha_instrutor= getpass.getpass("DIGITE SUA SENHA: ")

                    telefone_instrutor= input("DIGITE O SEU TELEFONE DE CONTATO: ")

                    inserir_admin(nome_instrutor, email_instrutor, senha_instrutor, telefone_instrutor)
                    print("Instrutor Cadastrado")
                    
                except Exception as d:
                    print(f"{d} <---- este erro ocorreu")
                    time(5)

            case d if escolha == 4: #admin login
               limpa()
               try: 
                email_instrutor = input("Digite o seu email usado na administração: ")
                
                senha_instrutor = getpass.getpass("Digita a sua senha: ")
                
                logado_admin = login_admin(email_instrutor, senha_instrutor)
                
                if logado_admin:
                    admin_view(logado_admin)
                
                else:
                    print("Login não foi possível\n")
               except Exception as a:
                   print(f"{a} este erro ocorreu, tente novamente")
                   time(5) 
              
            case e if escolha == 5:  #saida
                limpa()
                break
         
    except Exception as e:
        print(f"{e} : este erro ocorreu \n tente novamente ")











        #CRUD feito
        #bug no login do admin
        #consigo logar no user(aluno)
        #inserir admin e usuario corretos
        #ínserir aluno e instrutor em materias
        #encripitação  feito
        #checagem de encripitação feito