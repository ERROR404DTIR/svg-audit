import unittest,tempfile,pathlib,main
class Tests(unittest.TestCase):
 def test_accessible(self):
  with tempfile.TemporaryDirectory() as d:
   p=pathlib.Path(d)/'a.svg';p.write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1 1"><title>A</title></svg>');self.assertEqual(main.inspect(p),[])
 def test_missing_name(self):
  with tempfile.TemporaryDirectory() as d:
   p=pathlib.Path(d)/'a.svg';p.write_text('<svg xmlns="http://www.w3.org/2000/svg"/>');self.assertTrue(main.inspect(p))
