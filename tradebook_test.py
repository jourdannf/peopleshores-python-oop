from tradebook import Tradebook
from unittest import TestCase
from unittest import main
from trades import Stock
from decimal import Decimal

class TestTradebookConstructor(TestCase):

    def test_tradebook_creation(self):
        """test that tradebook is properly made"""
        tb = Tradebook()

        self.assertIsNotNone(tb)
        self.assertEqual(tb.reference_list, [])
        self.assertEqual(tb.small_trades_list, [])
        self.assertEqual(tb.big_trades_list, [])

class TestTradebookAdd(TestCase):

    def setUp(self):
        self.tradebook = Tradebook()

        self.s1 = Stock("id1", "FKI", "APPL", Decimal(100.00), 200, "buy")
        self.s2 = Stock("id2", "LOD", "FB", Decimal(50.00), 200, "sell")
        self.s3 = Stock("id3", "FKI", "WF", Decimal(20.00), 1000, "sell")
        self.s4 = Stock("id4", "SBJ", "NOS", Decimal(225.00), 200, "sell")
        self.s5 = Stock("id5", "EEN", "YOU", Decimal(25.00), 200, "sell")
        self.s6 = Stock("id2", "LOD", "FB", Decimal(200.00), 200, "sell")

    def tearDown(self):
        self.tradebook.reference_list = []
        self.tradebook.small_trades_list = []
        self.tradebook.big_trades_list = []

    # @patch.object(Stock, 'get_value', return_value=Decimal(100.00) * 200, new=Stock)
    # @patch('Stock.__eq__', return_value=True)
    def test_tradebook_add_first_only(self):
        """test tradebook adds first stock to reference_list"""
        print(type(self.s1))
        self.tradebook.add(self.s1)
        self.assertEqual(len(self.tradebook.reference_list), 1)
        self.assertEqual(len(self.tradebook.small_trades_list), 0)
        self.assertEqual(len(self.tradebook.big_trades_list), 0)

    def test_tradebook_mutliple_reference_only(self):
        """test tradebook adds first and following stock of same value to reference_list"""

        self.tradebook.add(self.s1)
        self.tradebook.add(self.s2)
        self.tradebook.add(self.s3)
        self.assertEqual(len(self.tradebook.reference_list), 2)
        self.assertEqual(len(self.tradebook.small_trades_list), 1)
        self.assertEqual(len(self.tradebook.big_trades_list), 0)
        

    def test_tradebook_add_one_less_than(self):
        """test tradebook so second stock trade added is less than first"""

        self.tradebook.add(self.s1)
        self.tradebook.add(self.s2)
        self.assertEqual(len(self.tradebook.reference_list), 1)
        self.assertEqual(len(self.tradebook.small_trades_list), 1)
        self.assertEqual(len(self.tradebook.big_trades_list), 0)
        

    def test_tradebook_add_one_more_than(self):
        """test tradebook so second stock trade added is more than first"""
      
        self.tradebook.add(self.s1)
        self.tradebook.add(self.s6)
        self.assertEqual(len(self.tradebook.reference_list), 1)
        self.assertEqual(len(self.tradebook.small_trades_list), 0)
        self.assertEqual(len(self.tradebook.big_trades_list), 1)

    def test_tradebook_add_multiple_less_than(self):
        """test tradebook so multiple stock trade is less than first"""
        
        self.tradebook.add(self.s1)
        self.tradebook.add(self.s2)
        self.tradebook.add(self.s5)
        self.assertEqual(len(self.tradebook.reference_list), 1)
        self.assertEqual(len(self.tradebook.small_trades_list), 2)
        self.assertEqual(len(self.tradebook.big_trades_list), 0)

    def test_tradebook_add_multiple_more_than(self):
        """test tradebook so multiple stock trade is more than first"""

        self.tradebook.add(self.s2)
        self.tradebook.add(self.s1)
        self.tradebook.add(self.s4)
        self.assertEqual(len(self.tradebook.reference_list), 1)
        self.assertEqual(len(self.tradebook.small_trades_list), 0)
        self.assertEqual(len(self.tradebook.big_trades_list), 2)
        

    def test_tradebook_add_less_and_more_thean(self):
        """test tradebook so mutliple stock tradeis more and less than first"""

        self.tradebook.add(self.s1)
        self.tradebook.add(self.s2)
        self.tradebook.add(self.s3)
        self.tradebook.add(self.s4)
        self.tradebook.add(self.s5)
        self.assertEqual(len(self.tradebook.reference_list), 2)
        self.assertEqual(len(self.tradebook.small_trades_list), 2)
        self.assertEqual(len(self.tradebook.big_trades_list), 1)

if __name__ == '__main__':
    main(verbosity=2)
