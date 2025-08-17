import streamlit as st 
import pandas as pd 
import yfinance as yf 


@st.cache_data # Armazena em CachÊ
def carregar_dados(empresas): 
    cotacoes_acao = yf.download(empresas,start="2010-01-01", end="2024-07-01" )  
    print(cotacoes_acao)
    return cotacoes_acao['Close']
    
@st.cache_data
def carregar_tickers_acoes():
    base_tickers = pd.read_csv("IBOV.csv", sep=";")
    tickers = list(base_tickers["Código"])
    tickers = [str(i)+".SA" for i in tickers]
    return tickers
    
    
acoes = carregar_tickers_acoes()
dados = carregar_dados(acoes)



st.write("""
## App de preços de ações
O gráfico abaixo representa a evolução do preços das ações ao longo dos anos""") # MarkDown

st.sidebar.header("Filtros")

# Filtros
lista_acoes = st.sidebar.multiselect("As ações para visualizar", dados.columns)
print(lista_acoes)
if lista_acoes:
    dados = dados[lista_acoes]
    if len(lista_acoes) == 1:
        acao_unica = lista_acoes[0]
        dados = dados.rename(columns={acao_unica: "Close"})


# Slider
data_inicial = dados.index.min().to_pydatetime()
data_final = dados.index.max().to_pydatetime()

intervalos = st.sidebar.slider("Selecione o periodo", 
                               min_value=data_inicial, 
                               max_value=data_final,
                               format="DD/MM/YYYY",
                               value=(data_inicial, data_final))

dados = dados.loc[intervalos[0]:intervalos[1]]

# Tabela em linha
st.line_chart(dados)

# Fim do arquivo


txt_performance_ativo = ""

if len(lista_acoes) == 0:
    lista_acoes = list(dados.columns)
elif len(lista_acoes)==1:
    dados = dados.rename(columns={acao_unica: "Close"}) 
    
carteira = [1000 for acao in lista_acoes]
total_inicial_carteira = sum(carteira)
    
    
for i, ativo in enumerate(lista_acoes):
    performace_ativo = float(dados[ativo].iloc[-1] /dados[ativo].iloc[0] -1) 
    txt_performance_ativo = txt_performance_ativo + f"  \n{ativo}: {performace_ativo:.2%}"
    
    carteira[i] *= (1+performace_ativo)
    
    if performace_ativo > 0:
        # :cor[texto]
        txt_performance_ativo = txt_performance_ativo + f"  \n{ativo}: :green[{performace_ativo:.1%}]"
    elif performace_ativo < 0:
        txt_performance_ativo = txt_performance_ativo + f"  \n{ativo}: :red[{performace_ativo:.1%}]"
    else:
        txt_performance_ativo = txt_performance_ativo + f"  \n{ativo}: {performace_ativo:.1%}"

total_final_carteira = sum(carteira)
performance_carteira = total_final_carteira / total_inicial_carteira - 1

txt_performance_carteira = ''

if performance_carteira > 0:
    # :cor[texto]
    txt_performance_carteira =  f"Performance da carteira de todos os ativos: :green{performance_carteira:.1%}"
elif performance_carteira < 0:
    txt_performance_carteira = f"Performance da carteira de todos os ativos: :red{performance_carteira:.1%}"
else:
    txt_performance_carteira = f"Performance da carteira de todos os ativos:  {performance_carteira:.1%}"


st.write(f"""
### Performace dos Ativos
Essa foi a performace dos ativos no periodo selecionados:
    
{txt_performance_ativo}
 
{txt_performance_carteira}
 """)
