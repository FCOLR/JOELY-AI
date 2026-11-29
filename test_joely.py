import os,tempfile,unittest
with tempfile.TemporaryDirectory() as tmp:
 os.environ['JOELY_HOME']=tmp
 import joely
 class Tests(unittest.TestCase):
  def test_memory(self):
   joely.remember('Python','Python supports functions')
   self.assertEqual(joely.recall('Python')[0][0],'Python')
   self.assertEqual(joely.recall('unrelated'),[])
  def test_persistence(self):
   joely.remember('database','persistent storage')
   with joely.db() as c: self.assertGreater(c.execute('select count(*) from memory').fetchone()[0],0)
 unittest.main()
