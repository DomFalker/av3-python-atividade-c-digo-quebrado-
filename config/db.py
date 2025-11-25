import psycopg2

def conexao():
    try:   
        conn = psycopg2.connect(
        dbname="fall",
        user="postgres",
        password="postgres",
        host = "localhost",
        port="5432"
    )
        print("Conexão estabelecida/Ação Concluída") #depois fazer uma condição sobre cadastro ou login
        return conn
    except Exception as e :
        print("erro de conexão!")