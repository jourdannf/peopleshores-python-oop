from trades import Trade
from main import get_trades_value

class Tradebook(object):
    def __init__(self):
        self.reference_list = []
        self.small_trades_list = []
        self.big_trades_list = []

    def add(self, trade):
        if not issubclass(type(trade), Trade):
            return

        if len(self.reference_list) == 0:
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
        count = len(list)
        totals = get_total_value(list)
        final_total = totals["sales"] + totals["purchases"]
        average = final_total / count
        return {"total": final_total, "avg": average}
    
    def print_reference_trade_statistics(self):
        stats = self.__calculate_stats(self.reference_list)
        print("Reference Trades Total: " + str(stats["total"]) + ", Reference Trades Average: " + str(stats["avg"]))

    def print_small_trades_statistics(self):
        stats = self.__calculate_stats(self.small_trades_list)
        print("Small Trades Total: " + str(stats["total"]) + ", Reference Trades Average: " + str(stats["avg"]))

    def print_large_trades_statistics(self):
        stats = self.__calculate_stats(self.big_trades_list)
        print("Large Trades Total: " + str(stats["total"]) + ", Reference Trades Average: " + str(stats["avg"]))