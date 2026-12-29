# Projeto 001 — Análise de Dados dos Repositórios da Microsoft

## 1. Sobre o projeto

Este projeto tem como objetivo realizar uma análise exploratória dos repositórios públicos da Microsoft disponíveis na plataforma GitHub, utilizando Python e Pandas.

A análise busca identificar as linguagens de programação mais utilizadas, os projetos com maior popularidade, a quantidade de forks e outras informações relevantes para compreender o perfil dos repositórios analisados.

## 2. Fonte dos dados

- **Plataforma:** GitHub
- **Organização:** Microsoft
- **API:** GitHub REST API
- **Endpoint:** `https://api.github.com/orgs/microsoft/repos?per_page=100&sort=updated`
- **Quantidade analisada:** 100 repositórios

## 3. Tecnologias utilizadas

- Python
- Pandas
- Requests
- GitHub API

## 4. Análises realizadas

Foram realizadas as seguintes análises:

1. Quantidade total de repositórios.
2. Quantidade de repositórios desenvolvidos em Python.
3. Linguagens de programação mais frequentes.
4. Top 10 projetos com mais estrelas.
5. Top 5 projetos com mais forks.
6. Média de estrelas dos repositórios.
7. Projeto com maior quantidade de issues abertas.
8. Identificação de repositórios sem linguagem principal identificada.

## 5. Resultados

### 5.1 Quantidade total de repositórios

Foram analisados **100 repositórios** retornados pela API.

### 5.2 Repositórios desenvolvidos em Python

Foram identificados **31 repositórios** cuja linguagem principal é Python.

### 5.3 Top 5 linguagens de programação

| Linguagem        | Quantidade |
| ---------------- | ---------: |
| Python           |         31 |
| TypeScript       |         15 |
| C++              |         11 |
| C#               |          9 |
| Jupyter Notebook |          8 |

A linguagem Python apresentou a maior frequência entre os repositórios analisados.

### 5.4 Top 10 projetos por quantidade de estrelas

| Projeto                               | Estrelas |
| ------------------------------------- | -------: |
| microsoft/markitdown                  |  203.949 |
| microsoft/vscode                      |  194.703 |
| microsoft/PowerToys                   |  142.820 |
| microsoft/generative-ai-for-beginners |  125.877 |
| microsoft/TypeScript                  |  112.185 |
| microsoft/terminal                    |  105.758 |
| microsoft/playwright                  |  103.261 |
| microsoft/Web-Dev-For-Beginners       |   97.359 |
| microsoft/ai-agents-for-beginners     |   83.979 |
| microsoft/AI-For-Beginners            |   72.169 |

O projeto `microsoft/markitdown` apresentou a maior quantidade de estrelas, com **203.949**.

### 5.5 Top 5 projetos por quantidade de forks

| Projeto                               |  Forks |
| ------------------------------------- | -----: |
| microsoft/generative-ai-for-beginners | 68.027 |
| microsoft/vscode                      | 43.498 |
| microsoft/ai-agents-for-beginners     | 27.499 |
| microsoft/Web-Dev-For-Beginners       | 16.279 |
| microsoft/markitdown                  | 15.676 |

O projeto `microsoft/generative-ai-for-beginners` apresentou a maior quantidade de forks, com **68.027**.

### 5.6 Média de estrelas

A média de estrelas dos 100 repositórios analisados foi de:

**22.676,15 estrelas.**

### 5.7 Projeto com mais issues abertas

O projeto com maior quantidade de issues abertas foi:

- **Projeto:** microsoft/vscode
- **Issues abertas:** 20.826

### 5.8 Repositórios sem linguagem identificada

Resultado: **Pendente de consulta.**

## 6. Interpretação dos resultados

A análise demonstra que Python foi a linguagem mais frequente entre os repositórios consultados, seguida por TypeScript e C++.

O projeto `microsoft/markitdown` liderou em quantidade de estrelas, enquanto `microsoft/generative-ai-for-beginners` apresentou o maior número de forks.

O Visual Studio Code também se destacou, aparecendo entre os projetos com mais estrelas e forks, além de apresentar a maior quantidade de issues abertas.

Esses indicadores mostram diferentes aspectos dos projetos: estrelas representam reconhecimento dos usuários, forks indicam cópias do repositório feitas por outros usuários e issues abertas representam demandas, problemas ou discussões registradas no projeto.

## 7. Conclusão

O projeto permitiu aplicar conceitos fundamentais de análise de dados utilizando Python e Pandas, desde a coleta de informações por meio de uma API até a exploração, filtragem, ordenação e interpretação dos dados.

A experiência também demonstrou como dados públicos podem ser transformados em informações úteis para identificar tendências e comparar projetos de software.

## 8. Limitações da análise

- Foram analisados apenas 100 repositórios retornados pela consulta.
- Os dados representam o momento em que a API foi consultada e podem mudar.
- A quantidade de estrelas, forks e issues não representa isoladamente a qualidade de um projeto.
- A análise não contempla necessariamente todos os repositórios públicos da Microsoft.

## 9. Aprendizados

Durante o desenvolvimento, foram praticados:

- Consumo de APIs com Python e Requests.
- Manipulação de dados com Pandas.
- Criação de DataFrames.
- Filtragem de registros.
- Contagem de valores.
- Ordenação de dados com `nlargest()`.
- Cálculo de média com `mean()`.
- Interpretação de resultados.

---

## 10. Missão 004 — Fechamento de Pandas + Avaliação Gerencial

### Parte 1 — Tarefas no código (`analise-microsoft.py`)

- [X] **Fechar o item 5.8:** Descobrir quantos repositórios estão sem linguagem definida na coluna `language` e listar o `full_name` deles *(dica: `.isna()` no Pandas)*.
- [X] **Testar a média de estrelas:** Calcular a **mediana** de `stargazers_count` e comparar com a média de **22.676,15**.
- [X] **Limpar o script:** Remover códigos comentados e variáveis antigas que não estão sendo usadas no resultado final.
- [X] **Atualizar o README:** Preencher o resultado do item **5.8** após rodar a consulta.

### Parte 2 — Avaliação Gerencial (responder na reunião de alinhamento)

- [X] **1. Média vs. Realidade:** A média deu ~22,6 mil estrelas. Com base no Top 10 e na mediana que você calcular, você diria para a diretoria que *"um repositório típico da Microsoft tem cerca de 22 mil estrelas"*? Por quê?
- [X] **2. Estrelas vs. Forks:** Três projetos do Top 5 de forks são educacionais (`generative-ai-for-beginners`, `ai-agents-for-beginners`, `Web-Dev-For-Beginners`). Por que cursos recebem proporcionalmente muito mais **forks** do que ferramentas como `PowerToys` ou `terminal`?
- [X] **3. Visão crítica de negócio:** O `microsoft/vscode` tem **20.826 issues abertas**. Se um diretor disser *"O VS Code está cheio de bugs e fora de controle"*, como você responderia usando contexto de dados?

---

**Status:** Em andamento — Missão 004.
**Projeto:** 001 — Repositórios da Microsoft.
**Área:** Análise de Dados.




---

Esse comando combina o método `.isna()`, que identifica onde há valores ausentes (`NaN`, `None` ou `NaT`) retornando `True`, com `.sum()`, que soma essas ocorrências. [[1](https://python.paanalytics.net/seo/como-tratar-valores-ausentes-pandas/), [2](https://www.ionos.com/pt-br/digitalguide/sites-de-internet/desenvolvimento-web/python-pandas-dataframe-isna/)]



.loc para selecionar uma coluna 


```python
#mostrar o nome desses vazios
NameNullCountLanguage= df.loc[df["language"].isna(),"full_name"]
```
