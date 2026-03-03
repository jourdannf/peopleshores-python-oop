from abc import ABCMeta, abstractmethod

class Trade(metaclass=ABCMeta):
    def __init__(self, utid, price, quantity):
        pass
    
    @abstractmethod
    def get_value():
        pass
    
class Stock(Trade):
    def __init__(self, utid, exchange, symbol, price, quantity, size):
        pass

    def get_value():
        pass
    
    def get_symbol():
        pass
    
    def get_exchange():
        pass

    def get_side():
        pass

    def __str__():
        pass
    
    def __eq__(self, other):
        pass
    
    def __ne__(self, other):
        pass

    def __gt__(self, other):
        pass

    def __lt__(self, other):
        pass

    __repr__ = __str__