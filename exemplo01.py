#pip install sqlalchemy pymysql 
#sqlalchemy (acesso ao banco de dados)  
#pymysql (um "drive" que faz a conexão)
from sqlalchemy import create_engine, text

# Váriaveis de conexão 
host = 'localhost'
user = 'root'
password = ''
database = 'exemplo_vendas_aula01'

engine = create_engine(f'mysql+pymysql://{user}:{password}@{host}/{database}')           #URL DE CONEXÃO

query = 'SELECT * FROM vendas WHERE valor > 1000'

# Estabelecendo a conexão:
with engine.connect() as conexao:
    resultados = conexao.execute(text(query))
    
# print(resultados)
    for item in resultados:
        print(f'Produto: {item[0]}, Data Venda: {item[1]}, Categoria: {item [2]}, Loja: {item [3]}, Valor: {item[4]}, Quantidade: {item[5]}')