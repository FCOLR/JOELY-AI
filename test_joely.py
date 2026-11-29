import tempfile, pathlib, unittest, joely
class Tests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory(); self.old=joely.ROOT; joely.ROOT=pathlib.Path(self.tmp.name)
 def tearDown(self): joely.ROOT=self.old; self.tmp.cleanup()
 def test_memory(self):
  joely.remember('Python','Python supports functions'); self.assertEqual(joely.recall('Python')[0][0],'Python'); self.assertEqual(joely.recall('unrelated'),[])
 def test_persistence(self):
  joely.remember('database','persistent storage'); self.assertTrue(joely.recall('database'))
