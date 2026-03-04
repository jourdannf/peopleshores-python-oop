from trades import Trade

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
    
    def print_reference_trade_statistics(self):
        pass

    def print_small_trades_statistics(self):
        pass

    def print_large_trades_statistics(self):
        pass