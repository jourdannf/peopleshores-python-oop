import csv
from trades import Stock

file_path = input("Enter the file path to the csv of trades: ")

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
        print(Stock(utid, exchange, symbol, price, quantity, side))
        count += 1
        
