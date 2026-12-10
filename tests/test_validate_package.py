import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from validate_package import validate
class PackageTests(unittest.TestCase):
 def test_package_validates(self): self.assertEqual(validate(),0)
if __name__=='__main__': unittest.main()
