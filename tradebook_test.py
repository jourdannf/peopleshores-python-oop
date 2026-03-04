from tradebook import Tradebook
from unittest import TestCase
from unittest import main
from unittest.mock import patch
from trades import Stock

class TestTradebookConstructor(TestCase):

    def test_tradebook_creation(self):
        """test that tradebook is properly made"""
        tb = Tradebook()

        self.assertIsNotNone(tb)
        self.assertEqual(tb.reference_list, [])
        self.assertEqual(tb.small_trades_list, [])
        self.assertEqual(tb.big_trades_list, [])
        self.assertEqual(Tradebook.count, 0)

class TestTradebookAdd(TestCase):

    def setUp(self):
        self.tradebook = Tradebook()

    def tearDown(self):
        self.tradebook.reference_list = []
        self.tradebook.small_trades_list = []
        self.tradebook.big_trades_list = []

    # @patch('Tradebook.reference_list', return_value=[Stock("id1", "FKI", "APPL", 100.00, 200, "buy")])
    # @patch('Stock.__eq__', return_value=True)
    def test_tradebook_add_first_only(self):
        """test tradebook adds first stock to reference_list"""
        s1 = Stock("id1", "FKI", "APPL", 100.00, 200, "buy")
        self.tradebook.add(s1)
        self.assertIn(len(self.tradebook.reference_list), 1)
        self.assertEqual(len(self.tradebook.small_trades_list), 0)
        self.assertEqual(len(self.tradebook.big_trades_list), 0)

    def test_tradebook_mutliple_reference_only(self):
        """test tradebook adds first and following stock of same value to reference_list"""
        s1 = Stock("id1", "FKI", "APPL", 100.00, 200, "buy")
        s2 = Stock("id2", "LOD", "FB", 50.00, 200, "sell")
        s3 = Stock("id3", "ODN", "MSFT", 20.00, 1000, "sell")
        self.tradebook.add(s1)
        self.tradebook.add(s2)
        self.tradebook.add(s3)
        self.assertEqual(len(self.tradebook.reference_list), 2)
        self.assertEqual(len(self.tradebook.small_trades_list), 1)
        self.assertEqual(len(self.tradebook.big_trades_list), 0)
        

    def test_tradebook_add_one_less_than(self):
        """test tradebook so second stock trade added is less than first"""
        s1 = Stock("id1", "FKI", "APPL", 100.00, 200, "buy")
        s2 = Stock("id2", "LOD", "FB", 50.00, 200, "sell")
        self.tradebook.add(s1)
        self.tradebook.add(s2)
        self.assertEqual(len(self.tradebook.reference_list), 1)
        self.assertEqual(len(self.tradebook.small_trades_list), 1)
        self.assertEqual(len(self.tradebook.big_trades_list), 0)
        

    def test_tradebook_add_one_more_than(self):
        """test tradebook so second stock trade added is more than first"""
        s1 = Stock("id1", "FKI", "APPL", 100.00, 200, "buy")
        s2 = Stock("id2", "LOD", "FB", 200.00, 200, "sell")
        self.tradebook.add(s1)
        self.tradebook.add(s2)
        self.assertEqual(len(self.tradebook.reference_list), 1)
        self.assertEqual(len(self.tradebook.small_trades_list), 0)
        self.assertEqual(len(self.tradebook.big_trades_list), 1)

    def test_tradebook_add_multiple_less_than(self):
        """test tradebook so multiple stock trade is less than first"""
        s1 = Stock("id1", "FKI", "APPL", 100.00, 200, "buy")
        s2 = Stock("id2", "LOD", "FB", 50.00, 200, "sell")
        s3 = Stock("id3", "LOD", "FB", 25.00, 200, "sell")
        self.tradebook.add(s1)
        self.tradebook.add(s2)
        self.tradebook.add(s3)
        self.assertEqual(len(self.tradebook.reference_list), 1)
        self.assertEqual(len(self.tradebook.small_trades_list), 2)
        self.assertEqual(len(self.tradebook.big_trades_list), 0)

    def test_tradebook_add_multiple_more_than(self):
        """test tradebook so multiple stock trade is more than first"""
        s1 = Stock("id1", "FKI", "APPL", 100.00, 200, "buy")
        s2 = Stock("id2", "LOD", "FB", 150.00, 200, "sell")
        s3 = Stock("id3", "LOD", "FB", 225.00, 200, "sell")
        self.tradebook.add(s1)
        self.tradebook.add(s2)
        self.tradebook.add(s3)
        self.assertEqual(len(self.tradebook.reference_list), 1)
        self.assertEqual(len(self.tradebook.small_trades_list), 0)
        self.assertEqual(len(self.tradebook.big_trades_list), 2)
        

    def test_tradebook_add_less_and_more_thean(self):
        """test tradebook so mutliple stock tradeis more and less than first"""
        s1 = Stock("id1", "FKI", "APPL", 100.00, 200, "buy")
        s2 = Stock("id2", "LOD", "FB", 50.00, 200, "sell")
        s3 = Stock("id3", "FKI", "WF", 20.00, 1000, "sell")
        s4 = Stock("id4", "SBJ", "NOS", 225.00, 200, "sell")
        s5 = Stock("id5", "EEN", "YOU", 25.00, 200, "sell")
        self.tradebook.add(s1)
        self.tradebook.add(s2)
        self.tradebook.add(s3)
        self.tradebook.add(s4)
        self.tradebook.add(s5)
        self.assertEqual(len(self.tradebook.reference_list), 2)
        self.assertEqual(len(self.tradebook.small_trades_list), 2)
        self.assertEqual(len(self.tradebook.big_trades_list), 1)
