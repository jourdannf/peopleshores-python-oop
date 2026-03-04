import trades_test
import tradebook_test 
from unittest import TestSuite
from unittest import defaultTestLoader
from unittest import TextTestRunner

def suite():
    suite = TestSuite()
    suite.addTests(defaultTestLoader.loadTestsFromModule(trades_test))
    suite.addTests(defaultTestLoader.loadTestsFromModule(tradebook_test))
    return suite


if __name__== '__main__':
    mySuite = suite()
    TextTestRunner(verbosity=0).run(mySuite)
