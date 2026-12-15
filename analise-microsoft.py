import pandas as pd
import requests

url = "https://api.github.com/orgs/microsoft/repos?per_page=100&sort=updated"

resposta = requests.get(url)

print(resposta.status_code)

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
#top5valores = df['stargazers_count'].nlargest(5)
#print(top5valores)



#Contar quantos repositorios tem

#dfTotal = df["id"].value_counts()
#print(dfTotal)

#output do terminal
"""
id
168008797     1
77063606      1
344190478     1
895508656     1
655806940     1
             ..
1208586847    1
1237927619    1
41443539      1
679462478     1
1373532005    1
Name: count, Length: 100, dtype: int64 | logo sei que tem 100 repositorios por conta do Length: 100 e que cada repositorio tem apenas 1 ID
"""



#filtra todas os repositorios que usam python
dfPython = df[df["language"].isin(["Python"])]

#conta o numero de linhas da coluna 
dfPythonContagem =len(dfPython)

print(dfPythonContagem)