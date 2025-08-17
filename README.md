# App de Preços de Ações

## Introdução

Este projeto apresenta um dashboard interativo para a análise e visualização da evolução de preços de ações. A aplicação foi desenvolvida em Python, utilizando Streamlit para a interface e Pandas para a manipulação dos dados.

## Funcionalidades

* **Seleção de Ativos:** Permite escolher uma ou mais ações para visualização através de um menu de seleção.
* **Filtro por Período:** Oferece um seletor de intervalo de datas para analisar a performance dos ativos em um período específico.
* **Gráfico de Evolução:** Exibe um gráfico de linhas que representa a evolução dos preços das ações selecionadas ao longo do tempo.
* **Análise de Performance:** Apresenta dados sobre o desempenho dos ativos no período selecionado.

## Instalação

Para executar este projeto localmente, siga os passos abaixo:

1.  **Clone o repositório (substitua pela URL do seu projeto):**
    ```bash
    git clone https://github.com/douglas-wesley/stock-analysis-dashboard.git
    ```

2.  **Acesse o diretório do projeto:**
    ```bash
    cd stock-analysis-dashboard
    ```

3.  **Instale as dependências a partir do arquivo `requirements.txt`:**
    ```bash
    pip install -r requirements.txt
    ```

## Uso

Após a instalação, execute o seguinte comando no terminal para iniciar o dashboard:

```bash
streamlit run app.py