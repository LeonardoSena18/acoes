import matplotlib as plt
import yfinance as yf
import pandas_datareader.data as web
import pandas
from matplotlib import matplotlib_fname

#ibov = yf.download("^BVSP", period="6mo")
#print(ibov["Close"].plot(figsize=(10,4)))

# ver grafico plt.pyplot.show()
ativos = ['PETR4.SA', 'VALE3.SA', 'ITUB4.SA', '^BVSP', 'MGLU3.SA']
#Media da ação dos ultimos 1 ano
ibov_y = yf.download(ativos[3], period="1d")
print(ibov_y.mean().round(3))
menor_minima = ibov_y['Low'].min()
print("minima = " , menor_minima)
'''
#Media da ação dos ultimos 6 meses
ibov_y = yf.download(ativos, period="yd")
print(ibov_y.mean().round(3))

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