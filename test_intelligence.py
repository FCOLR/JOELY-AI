import unittest, intelligence
class Tests(unittest.TestCase):
 def test_fast(self): self.assertEqual(intelligence.select('code',['coder:7b','coder:32b'],'coder:32b','fast'),'coder:7b')
 def test_deep(self): self.assertEqual(intelligence.select('reason',['coder:7b','deepseek-r1:32b'],'coder:7b','deep'),'deepseek-r1:32b')
