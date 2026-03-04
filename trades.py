from abc import ABCMeta, abstractmethod
import re

class Trade(metaclass=ABCMeta):
    def __init__(self, utid, price, quantity):
        self.utid = self.__verify_utid(utid)
        self.price = self.__verify_price(price)
        self.quantity = self.__verify_quantity(quantity)
        pass
    
    def __verify_utid(self, utid):
        if not isinstance(utid, str):
            raise TypeError("utid only accepts string values") 

        match = re.fullmatch(r"id\d+", utid)

        if not match:
            raise ValueError("utid is not in the correct format")
      
        return utid

    def __verify_price(self, price):
        if not (isinstance(price, float) or isinstance(price, int)):
            raise TypeError("price only accepts float or interger values")
        elif price <= 0 or price <= 0.0:
            raise ValueError("price doesn't accept negative or zero values")
        
        return price

    def __verify_quantity(self, quantity):
        if not isinstance(quantity, int):
            raise TypeError("quantity only accepts interger values")
        elif quantity <= 0:
            raise ValueError("quantity doesn't accept negative or zero values")

        return quantity


    @abstractmethod
    def get_value():
        pass
    
class Stock(Trade):
    def __init__(self, utid, exchange, symbol, price, quantity, side):
        super().__init__(utid, price, quantity)
        self.exchange = self.__verify_exchange(exchange)
        self.symbol = self.__verify_symbol(symbol)
        self.side = self.__verify_side(side)


    def __verify_exchange(self, exchange):
        if not isinstance(exchange, str):
            raise TypeError("exchange only accepts string values")
        elif exchange == "":
            raise ValueError("exchange doesn't accept empty strings")
        
        return exchange

    def __verify_symbol(self, symbol):
        if not isinstance(symbol, str):
            raise TypeError("symbol only accepts string values")
        elif symbol == "":
            raise ValueError("symbol doesn't accept empty strings")

        return symbol

    def __verify_side(self, side):
        if not isinstance(side, str):
            raise TypeError("side only accepts string values")
        elif not (side == "buy" or side == "sell"):
            raise ValueError("side only accepts the words 'buy' or 'sale' as values")

        return side

    def get_value(self):
        return self.price * self.quantity

    def __str__(self):
        return f"Stock[utid={self.utid}, exchange={self.exchange}, symbol={self.symbol}, price={self.price}, quantity={self.quantity}, side={self.side}]"
    
    def __eq__(self, other):
        return issubclass(type(other), Trade) and self.get_value() == other.get_value()
    
    def __ne__(self, other):
        if not issubclass(type(other), Trade):
            return true
        else:
            return self.get_value() != other.get_value()

    def __gt__(self, other):
        if issubclass(type(other), Trade):
            return self.get_value() > other.get_value()
        # What happens otherwise
        

    def __lt__(self, other):
        if issubclass(type(other), Trade):
            return self.get_value() < other.get_value()

    __repr__ = __str__