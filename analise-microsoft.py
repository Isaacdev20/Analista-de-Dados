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


#mostrar as linguagens mais usadas 
DfCountLanguage = df["language"].value_counts()
DfTop5Language = DfCountLanguage.nlargest(5)
#print(DfCountLanguage)
#print(DfTop5Language)

#mostra os 10 repositorios com mais estrelas
DfCountStar = df.nlargest(10,"stargazers_count")[["full_name","stargazers_count"]]
#print(DfCountStar.to_string(index=False))

#mostrar os que tem mais forks os 5 maiores
DfCountForks = df.nlargest(5,"forks_count")[["full_name","forks_count"]]
#print(DfCountForks.to_string(index=False))

#media de estrelas dos repositorios 
DfMeanStar = df['stargazers_count'].mean()
#print(DfMeanStar)

#Quantidade do repositorio com maior open issues 
MoreIssues = df.nlargest(1,"open_issues_count")[["full_name","open_issues_count"]]
#print(MoreIssues.to_string(index=False))

'''

print("TOTAL DE REPOSITÓRIOS:", len(df))

print("\nREPOSITÓRIOS PYTHON:")
print(dfPythonContagem)

print("\nTOP 5 LINGUAGENS:")
print(DfTop5Language)

print("\nTOP 10 PROJETOS POR ESTRELAS:")
print(DfCountStar.to_string(index=False))

print("\nTOP 5 PROJETOS POR FORKS:")
print(DfCountForks.to_string(index=False))

print("\nMÉDIA DE ESTRELAS:")
print(DfMeanStar)

print("\nPROJETO COM MAIS ISSUES:")
print(MoreIssues.to_string(index=False))
'''


'''

-----------------------------
MISSAO 4



'''

#saber quantos repositorios tem a coluna languase vazio

NullCountLanguage = df["language"].isna().sum()

#mostrar o nome desses vazios
NameNullCountLanguage= df.loc[df["language"].isna(),"full_name"]

#print(NameNullCountLanguage)

#mediana de estrelas
MedianStars = df["stargazers_count"].median()
print(MedianStars)
