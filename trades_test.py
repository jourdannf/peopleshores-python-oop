from unittest import TestCase
from unittest import main
from trades import Stock
from trades import Trade

class TestStockTradesCreation(TestCase):
    def test_stock_creation_all(self):
        """stock creation with all values test"""
        s1 = Stock("id1", "FKI", "APPL", 300.50, 500, "sell")

        self.assertIsNotNone(s1)
        self.assertEqual(s1.utid, "id1", "ID is incorrect")
        self.assertEqual(s1.exchange, "FKI", "Exchange is incorrect")
        self.assertEqual(s1.symbol, "APPL", "Symbol is incorrect")
        self.assertEqual(s1.price, 300.50, "Price is incorrect")
        self.assertEqual(s1.quantity, 500, "Quantity is incorrect")
        self.assertEqual(s1.side, "sell", "Side is incorrect")
    
    def test_stock_creation_missing(self):
        """stock creation with missing values"""
        with self.assertRaises(TypeError):
            Stock("id1", "FKI", 300.50, 500, "sell")
        
    def test_stock_creation_id_empty(self):
        """stock creation with an empty string for id"""
        with self.assertRaises(ValueError):
            Stock("", "FKI", "APPL", 300.50, 500, "sell")

    def test_stock_incorrect_utid_format_missing_id(self):
        """stock creation with an incorrect format for id: two random letters plus idx""" 
        with self.assertRaises(ValueError):
            Stock("jk9", "FKI", "APPL", 300.50, 500, "sell")

    def test_stock_incorrect_utid_format_no_number(self):
        """stock creation with utid that has no number attached to it"""
        with self.assertRaises(ValueError):
            Stock("idl", "FKI", "APPL", 300.50, 500, "sell")
    
    def test_stock_incorrect_utid_type_all_numerical(self):
        """stock creation with utid that's a number"""
        with self.assertRaises(TypeError):
            Stock(894, "FKI", "APPL", 300.50, 500, "sell")
        
    def test_stock_creation_exchange_empty(self):
        """stock creation with empty string for exchange name"""
        with self.assertRaises(ValueError):
            Stock("id1", "", "APPL", 300.50, 500, "sell")

    def test_stock_incorrect_exchange_all_numerical(self):
        """stock creation with exchange name that's all numbers"""
        with self.assertRaises(TypeError):
            Stock("id1", 907, "APPL", 300.50, 500, "sell")

    def test_stock_creation_symbol_empty(self):
        """stock creation with empty string for symbol"""
        with self.assertRaises(ValueError):
            Stock("id1", "FKI", "", 300.50, 500, "sell")

    def test_stock_incorrect_symbol_all_numerical(self):
        """stock creation with symbol that's all numbers"""
        with self.assertRaises(TypeError):
            Stock("id1", "FKI", 847, 300.50, 500, "sell")

    def test_stock_creation_price_zero(self):
        """stock creation with price that's zero"""
        with self.assertRaises(ValueError):
            Stock("id1", "FKI", "APPL", 0, 500, "sell")

    def test_stock_incorrect_price_string(self):
        """stock creation with price that's a string"""
        with self.assertRaises(TypeError):
            Stock("id1", "FKI", "APPL", "100.2", 500, "sell")

    def test_stock_creation_quantity_zero(self):
        """stock creation with quantity that's zero"""
        with self.assertRaises(ValueError):
            Stock("id1", "FKI", "APPL", 300.50, 0, "sell")

    def test_stock_incorrect_quantity_string(self):
        """stock creation with quantity that's a string"""
        with self.assertRaises(TypeError):
            Stock("id1", "FKI", "APPL", 300.50, "500", "sell")

    def test_stock_creation_side_not_buy_sell(self):
        """stock creation with side that's not buy or sell"""
        with self.assertRaises(ValueError):
            Stock("id1", "FKI", "APPL", 300.50, 500, "self")

    def test_stock_incorrect_side_all_numerical(self):
        """stock creation with side that's all numbers"""
        with self.assertRaises(TypeError):
            Stock("id1", "FKI", "APPL", 300.50, 500, 1)

    
class TestStockTradesMethods(TestCase):
    def setUp(self):
        self.s1 = Stock("id1", "FKI", "APPL", 100.00, 200, "buy")

    def test_get_value(self):
        """test for if get value method works on stock trade; should get price * quantity"""
        value = self.s1.get_value()
        expected_value = 20000.00

        self.assertIsNotNone(value)
        self.assertEqual(value, expected_value)
    
    def test_equals_same_stock_params(self):
        """test for equals operator when two stock trades are exactly the same"""
        s2 = Stock("id1", "FKI", "APPL", 100.00, 200, "buy")

        self.assertEqual(self.s1, s2)

    def test_equals_same_value_only(self):
        """test for equals operator when two stock trades are only the same in their values"""
        s2 = Stock("id2", "OEH", "FB", 100.00, 200, "sell")

        self.assertEqual(self.s1, s2)

    def test_not_equals_stocks_with_different_params_all(self):
        """test for not equals when stock trades have all parameters different"""
        s2 = Stock("id2", "OEH", "FB", 100.00, 250, "sell")
        
        self.assertNotEqual(self.s1, s2)

    def test_not_equals_stocks_with_same_symbol(self):
        """test for not equals when stock trades have all parameters different except for symbol"""
        s2 = Stock("id2", "OEH", "APPL", 100.00, 250, "sell")

        self.assertNotEqual(self.s1, s2)

    def test_not_equals_stocks_with_same_exchange(self):
        """test for not equals when stock trades have all parameters different except for exchange"""
        s2 = Stock("id2", "FKI", "FB", 100.00, 250, "sell")

        self.assertNotEqual(self.s1, s2)

    def test_str(self):
        """test that string method returns in correct format with correct values"""
        string_val = self.s1.__str__()

        self.assertEqual(string_val, "Stock[utid=id1, exchange=FKI, symbol=APPL, price=100.0, quantity=200, side=buy]")

    def test_greater_than(self):
        """test that s2 is greater than s1"""
        s2 = Stock("id2", "OEH", "FB", 200.00, 200, "sell")

        self.assertGreater(s2, self.s1)

    def test_less_than(self):
        """test that s2 is less than s2"""
        s2 = Stock("id2", "OEH", "FB", 50.00, 200, "sell")

        self.assertLess(s2, self.s1)

if __name__ == '__main__':
    main()

