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
dfQtdForks = len((df['forks']))
#print(dfQtdForks)


#as colunas com maiores forks (5 maiores)
top5valores = df['stargazers_count'].nlargest(5)
#print(top5valores)

#Contar quantos ids tem
dfTotal = df["id"].value_counts()
#print(len(dfTotal))

#filtra todas os repositorios que usam python
dfPython = df[df["language"].isin(["Python"])]

#conta o numero de linhas da coluna 
dfPythonContagem =len(dfPython)
#print(dfPythonContagem)

series = df
#print(df.loc["language"])

DfCountLanguage = df["language"].value_counts()
DfTop5Language = DfCountLanguage.nlargest(5)
#print(DfCountLanguage)
#print(DfTop5Language)