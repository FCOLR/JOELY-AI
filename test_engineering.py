import unittest,tempfile,pathlib,json,engineering
from unittest.mock import patch
class EngineeringTests(unittest.TestCase):
 def test_traversal(self):
  with self.assertRaises(ValueError): engineering.parse('{"files":{"../bad":"x"}}')
 def test_revisions_export(self):
  with tempfile.TemporaryDirectory() as d:
   fn=lambda *a,**k: json.dumps({'files':{'main.py':'print(1)'}})
   a=engineering.generate(d,'demo','build',fn,lambda q:[])
   b=engineering.generate(d,'demo','update',fn,lambda q:[])
   self.assertNotEqual(a['revision'],b['revision']); self.assertTrue(pathlib.Path(engineering.export(d,'demo')).exists())
 def test_no_docker(self):
  with tempfile.TemporaryDirectory() as d:
   engineering.snapshot(engineering.project(d,'demo'),{'test_x.py':'x'})
   with patch('engineering.shutil.which',return_value=None):
    with self.assertRaises(RuntimeError): engineering.test(d,'demo')
 def test_bad_name(self):
  with self.assertRaises(ValueError): engineering.project('/tmp','../bad')
