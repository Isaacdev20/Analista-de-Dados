import pandas as pd
import requests

url = "https://api.github.com/orgs/microsoft/repos?per_page=100&sort=updated"

resposta = requests.get(url)

#print(resposta.status_code)

dados = resposta.json()


#Mostra a tabela no terminal 
df = pd.DataFrame(dados)
#print(df)


#Retornar o nome dos repositorios 
#print( df['name'])

#Retorna a linguagem de programção de cada repositorio
#print( df['language'])

#Retornar a quantidade de forks
#print(df['forks'])

#as colunas com maiores forks (5 maiores)
top5valores = df['stargazers_count'].nlargest(5)
print(top5valores)