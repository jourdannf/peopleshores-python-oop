import csv
from trades import Stock
from tradebook import Tradebook

tb = Tradebook()
allTrades = []
print("Welcome To Our Trades Auditing System")
file_path = input("Enter the file path to the csv of trades you want to analyze: ")

with open(file_path) as csvfile:
    reader = csv.reader(csvfile, delimiter=';')
    count = 1

    for row in reader:
        if count == 4:
            break

        utid = "id" + str(count)
        exchange = row[1]
        symbol = row[2]
        quantity = int(row[3])
        price = float(row[4])
        side = row[5]
        stock = Stock(utid, exchange, symbol, price, quantity, side)
        allTrades.append(stock)
        tb.add(stock)
        count += 1

#grab every stock from list
#get value of stock
#add it to total
#return total
#get_total_value(trades_li)

def get_total_value(trades_li, symbol=None, exchange=None):
    total_purchases = 0.0
    total_sales = 0.0
    for trade in trades_li:
        if (symbol != None and trade.symbol != symbol) or (exchange!= None and trade.exchange != exchange):
            continue
        
        if trade.side == "buy":
            total_purchases += trade.get_value()
        else:
            total_sales = trade.get_value()

    return {"purchases":total_purchases, "sales":total_sales}

while True:
    print("\nMenu")
    print("1. Summarize total value of all trades for this day \n2. Summarize total value of trades by symbol \n3. Summarize total value of trades by exchange")

    option = int(input(""))

    totals = None

    if option == 1:
        totals = get_total_value(allTrades)

    if option == 2:
        symbol = input("Enter the symbol you want to filter by: ").upper()
        totals = get_total_value(allTrades, symbol)
    if option == 3:
        exchange = input("Enter the exchange you want to filter by: ").upper()
        totals = get_total_value(allTrades, exchange=exchange)

    print("Total purchases are " + str(totals["purchases"]))
    print("Total sales are " + str(totals["sales"]))