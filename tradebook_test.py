from tradebook import Tradebook
from unittest import TestCase
from unittest.mock import patch

class test_tradebook_constructor(TestCase):

    @patch('Tradebook.reference_list', return_value=[])
    @patch('Tradebook.small_trades_list', return_value=[])
    @patch('Tradebook.big_trades_list', return_value=[])
    def test_tradebook_creation(self):
        """test that tradebook is properly made"""
        tb = Tradebook()

        self.assertIsNotNone(tb)
        self.assertEquals(tb.reference_list, [])
        self.assertEquals(tb.small_trades_list, [])
        self.assertEquals(tb.big_trades_list, [])

class test_tradebook_add(TestCase):

    def test_tradebook_add_first_only():
        """test tradebook adds first stock to reference_list"""