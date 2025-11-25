import bcrypt




def criotpgrafar_user(senha_aluno):
   password_aluno_bytes = senha_aluno.encode('utf-8')

   salt = bcrypt.gensalt()

   hashed_aluno = bcrypt.hashpw(password_aluno_bytes, salt)

   return hashed_aluno

def checar_password_aluno(senha_aluno, hashed_aluno):

   password_aluno_bytes = senha_aluno.encode('utf-8')

   return bcrypt.checkpw(password_aluno_bytes, hashed_aluno)



def criotpgrafar_admin(senha_instrutor):
   password_instrutor_bytes = senha_instrutor.encode('utf-8')

   salt = bcrypt.gensalt()

   hashed_admin= bcrypt.hashpw(password_instrutor_bytes, salt)

   return hashed_admin

def checar_password_admin(senha_instrutor, hashed_admin):

   password_instrutor_bytes = senha_instrutor.encode('utf-8')

   return bcrypt.checkpw(password_instrutor_bytes, hashed_admin)