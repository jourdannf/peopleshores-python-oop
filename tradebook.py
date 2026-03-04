from trades import Trade

class Tradebook(object):
    def __init__(self):
        self.reference_list = []
        self.small_trades_list = []
        self.big_trades_list = []

    def add(self, stock):
        if not issubclass(type(stock), Trade):
            return

        if len(self.reference_list) == 0:
            # self.reference.append(stock)
            return

        reference_trade = self.reference_list
        
        # if stock >
    
    def print_reference_trade_statistics(self):
        pass

    def print_small_trades_statistics(self):
        pass

    def print_large_trades_statistics(self):
        pass