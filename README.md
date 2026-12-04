# 💱 Currency Exchange Rate ETL Pipeline

A simple automated *ETL (Extract, Transform, Load) pipeline* built with Python that fetches daily foreign exchange rates (*USD, **EUR, and **AUD* to *BRL*) from a public REST API, adds timestamps, and appends historical records into a structured CSV file (cotacoes.csv).

## 🛠️ Technologies Used
- *Python 3* (requests, csv, datetime, os)
- *Frankfurter REST API* (European Central Bank exchange rates)

## ⚙️ How It Works
1. *Extract:* Requests real-time exchange rates for USD, EUR, and AUD against the Brazilian Real (BRL).
2. *Transform:* Formats the current date and time (YYYY-MM-DD HH:MM:SS) for each currency pair.
3. *Load:* Appends the cleaned records incrementally to cotacoes.csv without overwriting previous history.

## 🚀 How to Run
1. Install the required library:
   bash
   pip install requests
   
2. Run the script:
   bash
   python dolar.py
   
