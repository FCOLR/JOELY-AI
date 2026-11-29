import json, urllib.request, platform, os, re

def models():
 with urllib.request.urlopen('http://127.0.0.1:11434/api/tags',timeout=4) as r:
  return [m['name'] for m in json.load(r)['models']]

def select(question, available, default, mode='auto'):
 if not available: raise RuntimeError('No local models installed. Install a model in Ollama.')
 coding=bool(re.search(r'\b(code|python|javascript|debug|program|software|function)\b',question,re.I))
 def size(m):
  match=re.search(r':(\d+(?:\.\d+)?)b',m); return float(match[1]) if match else 10
 candidates=available
 if mode=='deep': candidates=[m for m in available if 'deepseek-r1' in m] or available
 elif coding: candidates=[m for m in available if 'coder' in m] or available
 if mode=='fast': return min(candidates,key=size)
 if mode=='deep': return max(candidates,key=size)
 return default if default in candidates else min(candidates,key=size)

def diagnostics():
 try: installed=models(); error=''
 except Exception as e: installed=[]; error=str(e)
 return {'platform':platform.platform(),'cpu_threads':os.cpu_count(),'models':installed,'ollama_error':error,'server':'running'}
