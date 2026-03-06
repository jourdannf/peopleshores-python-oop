from trades import Stock
from tradebook import Tradebook
from decimal import Decimal

stock1 = Stock("id1", "CHX", "FB", Decimal(100.00), 120, "sell")
print(stock1)
stock2 = Stock("id2", "NASDAQ", "AAPL", Decimal(150.50), 75, "buy")
print(stock2)
stock3 = Stock("id3", "CHX", "ORCL", Decimal(70.22), 160, "sell")
print(stock3)
stock4 = Stock("id4", "NYSE", "F", Decimal(50.34), 200, "buy")
print(stock4)
stock5 = Stock("id5", "NASDAQ", "AAPL", Decimal(155.99), 65, "buy")
print(stock5)
stock6 = Stock("id6", "NASDAQ", "F", Decimal(55.12), 200, "buy")
print(stock6)
stock7 = Stock("id7", "NYSE", "FB", Decimal(100.34), 120, "sell")
print(stock7)
stock8 = Stock("id8", "CHX", "AAPL", Decimal(150.44), 75, "buy")
print(stock8)
stock9 = Stock("id9", "NYSE", "AAPL", Decimal(150.73), 80, "sell")
print(stock9)
stock10 = Stock("id10", "CHX", "ORCL", Decimal(75.89), 170, "sell")
print(stock10)

# Call the Tradebook constructor
tradebook = Tradebook()
 
# Add the trades to the Tradebook
tradebook.add(stock1)
tradebook.add(stock2)
tradebook.add(stock3)
tradebook.add(stock4)
tradebook.add(stock5)
tradebook.add(stock6)
tradebook.add(stock7)
tradebook.add(stock8)
tradebook.add(stock9)
tradebook.add(stock10)
 
# Generate and print the statistics
tradebook.print_reference_trades_statistics()
tradebook.print_small_trades_statistics()
tradebook.print_large_trades_statistics()
