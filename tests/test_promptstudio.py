import unittest,sys,os
sys.path.insert(0,os.path.join(os.path.dirname(__file__),'..'))
import promptstudio
class T(unittest.TestCase):
 def test_module(self):self.assertTrue(hasattr(promptstudio,'main'))
if __name__=='__main__':unittest.main()
