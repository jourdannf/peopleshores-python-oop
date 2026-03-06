from trades import Trade
from functools import reduce
from decimal import Decimal

class Tradebook(object):
    def __init__(self):
        self.reference_list = []
        self.small_trades_list = []
        self.big_trades_list = []

    def add(self, trade):
        if not issubclass(type(trade), Trade):
            return

        if len(self.reference_list) == 0:
            print("Length is zero")
            self.reference_list.append(trade)
            return

        reference_trade = self.reference_list[0]
        
        if trade > reference_trade:
            self.big_trades_list.append(trade)
        elif trade < reference_trade:
            self.small_trades_list.append(trade)
        else:
            self.reference_list.append(trade)

    def __calculate_stats(self, list):
        total = Decimal(0.0)

        for trade in list:
            total += trade.get_value()
        
        average = total / len(list)
        return {"total": total, "avg": average}

    def print_reference_trades_statistics(self):
        stats = self.__calculate_stats(self.reference_list)
        print("Reference Trades Total: " + str(stats["total"]) + ", Reference Trades Average: " + str(stats["avg"]))

    def print_small_trades_statistics(self):
        stats = self.__calculate_stats(self.small_trades_list)
        print("Small Trades Total: " + str(stats["total"]) + ", Small Trades Average: " + str(stats["avg"]))

    def print_large_trades_statistics(self):
        stats = self.__calculate_stats(self.big_trades_list)
        print("Large Trades Total: " + str(stats["total"]) + ", Big Trades Average: " + str(stats["avg"]))