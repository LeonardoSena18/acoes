import matplotlib as plt
import pandas as pd
import yfinance as yf
import pandas_datareader.data as web
import pandas
from matplotlib import matplotlib_fname

#ibov = yf.download("^BVSP", period="6mo")
#print(ibov["Close"].plot(figsize=(10,4)))

#função para baixar dados das acoes e calcular media, minimo e maximo
def dados(periodo: str = "1y"):
    ativos = ['PETR4.SA', 'VALE3.SA', 'ITUB4.SA', 'MGLU3.SA']
    ibov_y = yf.download(ativos, period=periodo)

    resultados = {}

    for acao in ativos:
        resultados[acao] = {
            'media' : ibov_y['Close'][acao].mean().round(3),
            'minima' : ibov_y['Low'][acao].min(),
            'maxima' : ibov_y['High'][acao].max()
        }
    return pd.DataFrame(resultados).T
    ''' --- Como usar a função ---
    tabela = dados('6mo')
    print(tabela)

    # Exemplo de como pegar um valor específico retornado:
    print('\nMédia da PETR4:', tabela.loc['PETR4.SA', 'Media'])'''

tabela = dados("1d")
minima = tabela.loc['PETR4.SA', 'minima']
print(minima)

# ver grafico: plt.pyplot.show()
#Media da ação dos ultimos 1 ano
#qtd_acoes = len(ativos)



#print(maum)

#Media da ação dos ultimos 1 ano

'''
#Media da ação dos ultimos 6 meses
ibov_y = yf.download(ativos, period="6mo")
for acao in ativos:
    media_six = ibov_y['Close'][acao].mean().round(3)
    print(f'A média da ação {acao} é {media_six}')
    menor_minima = ibov_y['Low'][acao].min()
    print(f'A mínima da ação {acao} é {menor_minima:.3f}')
    
#Media da ação no ultimo mes
ibov_y = yf.download(ativos, period="yd")
print(ibov_y.mean().round(3))

#Media da ação dos ultimos 3 dias
ibov_y = yf.download(ativos, period="yd")
print(ibov_y.mean().round(3))

#Menor valor dos ultimos tres dias


#Se valor for igual ao menor valor dos ultimos tres dias, comprar 1


#Se valor for 5% maior do que o valor de hoje; vender todas, menos 1


#Se o valor for maior que 8% do valor total gasto; comprar 1


#Se o valor for 10% menor que o valor total gasto; comprar 1
#menor_fechamento = dados['Close'].min()
#menor_minima = dados['Low'].min()
'''
