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

## 10. Missão 005 — Pipeline ETL + SQL Completo (Nível Médio/Grande)

> **Objetivo da sprint:** Sair de um script exploratório simples e construir uma base SQL estruturada com **múltiplas páginas da API**, **duas tabelas relacionadas** e um pacote completo de **13 consultas SQL** (do básico ao intermediário) + **insights executivos**.

### Parte 1 — Pipeline de Dados / ETL (`carregar_banco.py`)

- [ ] **Coleta paginada (300 repositórios):** Buscar **3 páginas** da API do GitHub (`per_page=100&page=1`, `2` e `3`) usando um loop `for`, juntando tudo em um único DataFrame.
- [ ] **Limpeza e seleção de colunas:** Remover possíveis duplicatas por `id` e manter apenas as colunas úteis:
  `id`, `name`, `full_name`, `language`, `stargazers_count`, `forks_count`, `open_issues_count`, `created_at`, `updated_at`.
- [ ] **Persistência da tabela `repositorios`:** Salvar o DataFrame limpo no banco de dados (SQLite com `sqlite3` + `df.to_sql(...)`, ou PostgreSQL) usando `if_exists="replace"`.
- [ ] **Modelagem da 2ª tabela (`linguagens_categoria`):** Criar uma tabela auxiliar no mesmo banco relacionando `language` com uma `categoria` (ex.: `Python -> Dados/IA`, `Jupyter Notebook -> Dados/IA`, `TypeScript -> Web`, `JavaScript -> Web`, `C++ -> Sistemas`, `Rust -> Sistemas`, `C# -> Enterprise`, etc.) para praticar `JOIN`.
- [ ] **Log de execução:** Exibir no terminal quantos repositórios foram coletados, quantos foram salvos e confirmar o sucesso da carga.

### Parte 2 — Consultas SQL Fundamentais (`consultas.sql`)

- [ ] **Q01 (Contagem total):** Quantidade total de repositórios na tabela `repositorios` (`COUNT(*)`).
- [ ] **Q02 (Filtro composto):** Listar `full_name` e `stargazers_count` dos repositórios em **Python** com **mais de 1.000 estrelas** (`WHERE ... AND ...`), ordenados do maior para o menor.
- [ ] **Q03 (Top 10 Estrelas):** Top 10 projetos com mais estrelas trazendo `full_name`, `language` e `stargazers_count`.
- [ ] **Q04 (Top 10 Forks):** Top 10 projetos com mais forks trazendo `full_name`, `language` e `forks_count`.
- [ ] **Q05 (Valores nulos):** Listar os repositórios com `language IS NULL` e contar quantos são.
- [ ] **Q06 (Busca textual com `LIKE`):** Encontrar todos os projetos educacionais cujo nome contenha `"beginners"` (dica: `LOWER(name) LIKE '%beginners%'`), mostrando estrelas e forks.

### Parte 3 — Agregações e Agrupamentos (`GROUP BY` e `HAVING`)

- [ ] **Q07 (Top 10 Linguagens):** Ranking das 10 linguagens com mais repositórios (ignorando nulos).
- [ ] **Q08 (Raio-X por linguagem):** Para cada linguagem, calcular: quantidade de repos (`COUNT`), soma de estrelas (`SUM`), média de estrelas arredondada (`ROUND(AVG(...), 2)`) e maior estrela (`MAX`), ordenado pela soma de estrelas.
- [ ] **Q09 (Filtro após agrupamento com `HAVING`):** Mostrar apenas as linguagens que possuem **pelo menos 5 repositórios** E **média de estrelas maior que 5.000**.
- [ ] **Q10 (Evolução anual):** Contar quantos repositórios foram criados por ano extraindo o ano de `created_at` *(SQLite: `SUBSTR(created_at, 1, 4)` | PostgreSQL: `EXTRACT(YEAR FROM created_at::timestamp)`)*.

### Parte 4 — SQL Intermediário (`CASE WHEN`, Métricas Derivadas e `JOIN`)

- [ ] **Q11 (Segmentação com `CASE WHEN`):** Classificar cada repositório em faixas de popularidade:
  - `Gigante`: >= 50.000 estrelas
  - `Popular`: 5.000 a 49.999 estrelas
  - `Médio`: 500 a 4.999 estrelas
  - `Pequeno`: < 500 estrelas
  Contar quantos repositórios existem em cada faixa.
- [ ] **Q12 (Taxa Forks/Estrelas):** Para repositórios com mais de 1.000 estrelas, calcular `ROUND(forks_count * 1.0 / stargazers_count, 2) AS taxa_fork_estrela` e listar os **Top 10** com maior taxa.
- [ ] **Q13 (`LEFT JOIN` entre tabelas):** Juntar `repositorios` com `linguagens_categoria` (tratando linguagens sem categoria como `'Outros'` com `COALESCE`) e calcular, por categoria: quantidade de repos, total de estrelas e total de forks.

### Parte 5 — Entrega Profissional & Relatório Executivo

- [ ] **Documentação das queries:** Salvar todas as 13 consultas organizadas e comentadas em `consultas.sql` (cada query com a pergunta de negócio acima).
- [ ] **Script executor (opcional, bônus):** Criar um `executar_consultas.py` que lê/executa as queries no banco e imprime os resultados formatados no terminal.
- [ ] **Mini-relatório de negócios (no README ou no chat):** Responder com base nos números das suas queries:
  1. Qual **categoria de tecnologia** concentra mais estrelas e mais forks na Microsoft?
  2. Em qual **faixa de popularidade** está a maioria dos repositórios?
  3. Quais projetos se destacaram na **taxa de forks por estrela** e o que eles têm em comum?

---

**Status:** Em andamento — Missão 005.  
**Projeto:** 001 — Repositórios da Microsoft.  
**Área:** Análise de Dados.

---

Esse comando combina o método `.isna()`, que identifica onde há valores ausentes (`NaN`, `None` ou `NaT`) retornando `True`, com `.sum()`, que soma essas ocorrências. [[1](https://python.paanalytics.net/seo/como-tratar-valores-ausentes-pandas/), [2](https://www.ionos.com/pt-br/digitalguide/sites-de-internet/desenvolvimento-web/python-pandas-dataframe-isna/)]

`.loc` para selecionar uma coluna:

```python
#mostrar o nome desses vazios
NameNullCountLanguage= df.loc[df["language"].isna(),"full_name"]
```
