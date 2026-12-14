# 📊 Análise de Repositórios da Microsoft no GitHub

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Requests](https://img.shields.io/badge/Requests-HTTP-2CA5E0?style=for-the-badge)
![GitHub API](https://img.shields.io/badge/GitHub-REST%20API-181717?style=for-the-badge&logo=github&logoColor=white)

Projeto de análise de dados em Python que consome a **API pública do GitHub** para coletar, estruturar e analisar os repositórios da organização **Microsoft** utilizando `requests` e `pandas`.

---

## 🎯 Objetivos do Exercício

O desafio consiste em estruturar um script em Python capaz de:

- [x] Consumir os dados da API do GitHub e criar uma tabela com **Pandas** (`DataFrame`).
- [x] Exibir o **nome** dos repositórios (`name`).
- [x] Exibir a **linguagem de programação** principal (`language`).
- [x] Exibir a **quantidade de estrelas** (`stargazers_count`).
- [x] Exibir a **quantidade de forks** (`forks`).
- [x] Identificar os **5 projetos com maiores métricas** e exibir o resultado no terminal.

---

## ⭐ Repositórios em Destaque

Alguns repositórios selecionados durante a exploração dos dados:

| Repositório | Linguagem | Estrelas (`stargazers_count`) |
| :--- | :--- | :---: |
| `playwright-cli` | TypeScript | 15.748 |
| `TokenEconomizer` | Python | 8.498 |
| `UFO` | Python | 8.498 |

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
   Utiliza o método `.nlargest(5)` para extrair e imprimir no terminal os 5 maiores valores da coluna `forks`:
   ```python
   top5valores = df['forks'].nlargest(5)
   print(top5valores)
   ```

> **💡 Dica:** Para listar os 5 repositórios com mais **estrelas** exibindo também nome, linguagem e forks, basta utilizar:
> ```python
> top5_estrelas = df.nlargest(5, 'stargazers_count')[['name', 'language', 'stargazers_count', 'forks']]
> print(top5_estrelas)
> ```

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
