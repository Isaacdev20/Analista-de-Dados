Escolhi os repositorios:
`playwright-cli`, ` "stargazers_count": 15748`,`"language": "TypeScript"`

# 📊 Análise de Repositórios da Microsoft no GitHub

`TokenEconomizer , "stargazers_count": 8498`, `"language": "Python",`
![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](<https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas&logoColor=white>)
![Requests](https://img.shields.io/badge/Requests-HTTP-2CA5E0?style=for-the-badge)
![GitHub API](<https://img.shields.io/badge/GitHub-REST%20API-181717?style=for-the-badge&logo=github&logoColor=white>)

`UFO`, `"stargazers_count": 8498`, `"language": "Python"`
Projeto de análise de dados em Python que consome a **API pública do GitHub** para coletar, estruturar e analisar os repositórios da organização **Microsoft** utilizando `requests` e `pandas`.

---

## 🎯 Objetivos do Exercício

O desafio consiste em estruturar um script em Python capaz de:

- [X] Consumir os dados da API do GitHub e criar uma tabela com **Pandas** (`DataFrame`).
- [X] Exibir o **nome** dos repositórios (`name`).
- [X] Exibir a **linguagem de programação** principal (`language`).
- [X] Exibir a **quantidade de estrelas** (`stargazers_count`).
- [X] Exibir a **quantidade de forks** (`forks`).
- [X] Identificar os **5 projetos com maiores métricas** e exibir o resultado no terminal.

---

## 🔍 Como o Código Funciona (`analise-microsoft.py`)

O script [`analise-microsoft.py`](./analise-microsoft.py) segue um fluxo simples e direto de extração e análise de dados:

1. **Coleta de dados via API:**
   Faz uma requisição `GET` para o endpoint oficial do GitHub buscando até **100 repositórios** da Microsoft ordenados pela última atualização:

   ```python
   url = "https://api.github.com/orgs/microsoft/repos?per_page=100&sort=updated"
   resposta = requests.get(url)
   dados = resposta.json()
   ```
2. **Estruturação em Tabela (DataFrame):**
   Converte o retorno JSON em um `DataFrame` do Pandas para facilitar a manipulação das colunas:

   ```python
   df = pd.DataFrame(dados)
   ```
3. **Exploração de Colunas (disponíveis no código):**
   O script contém trechos comentados prontos para inspecionar rapidamente:

   - `resposta.status_code` — status HTTP da requisição.
   - `df` — tabela completa retornada pela API.
   - `df['name']` — nome de cada repositório.
   - `df['language']` — linguagem de programação predominante.
   - `df['forks']` — número de forks.
4. **Ranking dos Top 5:**
   Utiliza o método `.nlargest(5)` para extrair e imprimir no terminal os 5 maiores valores da coluna `stargazers_count`:

```python
top5_estrelas = df.nlargest(5, 'stargazers_count')[['name', 'language', 'stargazers_count', 'forks']]
print(top5_estrelas)
```

---

## 🚀 Como Executar o Projeto

### Pré-requisitos

Certifique-se de ter o **Python 3** instalado em sua máquina.

### 1. Instale as dependências

```bash
pip install pandas requests
```

### 2. Execute o script

```bash
python analise-microsoft.py
```

---

## 📁 Estrutura do Projeto

```text
ANALISTA DE DAOS/
├── analise-microsoft.py   # Script principal de coleta e análise via API do GitHub
└── README.md              # Documentação do projeto
```


---


## MISSÃO 003 — Análise exploratória de dados (EDA)



Agora quero que você deixe de simplesmente mostrar dados e comece a encontrar informações relevantes.

Nova demanda da gerência:

A Microsoft possui centenas de projetos públicos. Precisamos entender o comportamento desses repositórios e identificar padrões.
Requisitos da missão
Utilizando o mesmo DataFrame, desenvolva as seguintes análises:
ID	Solicitação	Indicador
01	Quantos repositórios existem?	Total de registros
02	Quantos utilizam Python?	Contagem por linguagem
03	Quais são as 5 linguagens mais utilizadas?	Frequência
04	Quais são os 10 projetos mais populares?	Estrelas
05	Quais são os 5 projetos com mais forks?	Forks
06	Qual é a média de estrelas dos projetos?	Média
07	Qual projeto possui mais issues abertas?	Issues
Novos conhecimentos que você precisará pesquisar
Quero que aprenda a utilizar:

- value_counts()
- mean()
- max()
- sort_values()
- nlargest()
- isnull()
- describe()
  Não precisa aprender tudo de uma vez. Consulte a documentação do Pandas.

4. Entrega profissional
   Além do código, quero que você escreva uma pequena análise executiva respondendo:
5. Qual linguagem domina os projetos analisados?
6. Qual projeto apresenta maior popularidade?
7. O que você percebeu sobre os projetos com mais estrelas?
8. Que conclusão você apresentaria à gerência?
   Padrão de entrega

- Arquivo Python atualizado.
- Resultados das sete análises.
- Conclusão executiva.
- Explicação das funções Pandas utilizadas.

Uma orientação: não quero que você apenas execute funções. Quero que entenda por que está utilizando cada uma delas.

Estamos desenvolvendo seu raciocínio analítico, não apenas sua capacidade de programar.

Quando terminar, envie seu código. Vou fazer uma revisão técnica como se estivesse avaliando o trabalho de um analista da minha equipe.
