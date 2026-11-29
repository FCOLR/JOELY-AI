import unittest,tempfile,pathlib
from unittest.mock import patch
import joely,learning
class Tests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory(); self.old=joely.ROOT; joely.ROOT=pathlib.Path(self.tmp.name)
 def tearDown(self): joely.ROOT=self.old; self.tmp.cleanup()
 def test_offline(self):
  with patch('joely.infer',return_value='answer'),patch('learning.research') as r:
   self.assertEqual(joely.ask('python')['route'],'offline'); r.assert_not_called()
 def test_learning(self):
  with patch('joely.infer',return_value='answer'),patch('learning.research',return_value=[{'title':'Python','body':'functions','source':'https://en.wikipedia.org/?curid=1'}]):
   self.assertEqual(joely.ask('python',True,True)['route'],'research'); self.assertIn('UNVERIFIED',joely.recall('python')[0][1]); self.assertEqual(len(joely.history()),1)
 def test_failure(self):
  with patch('joely.infer',return_value='answer'),patch('learning.research',side_effect=OSError('offline')):
   self.assertIn('unavailable',joely.ask('python',True,True)['warning'])
 def test_routing(self):
  self.assertEqual(learning.route('x',[],True,lambda *_:'research'),'research')
 def test_cache(self):
  with patch('joely.infer',side_effect=lambda *a: 'research' if len(a)>2 else 'answer'),patch('learning.research',return_value=[{'title':'Python','body':'functions','source':'https://en.wikipedia.org/?curid=1'}]) as r:
   joely.ask('python',True); self.assertEqual(joely.ask('python',True)['route'],'cached'); self.assertEqual(r.call_count,1)
if __name__=='__main__': unittest.main()
