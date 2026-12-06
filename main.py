import matplotlib
import yfinance as yf
import pandas

dados = yf.download("^BVSP", period="6mo")
#teste