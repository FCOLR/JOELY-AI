"""Bounded public research using Wikipedia's search API; no arbitrary URL execution."""
import json, urllib.request, urllib.parse, time, re
from concurrent.futures import ThreadPoolExecutor

class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*args,**kwargs): return None

def api(params):
 url='https://en.wikipedia.org/w/api.php?'+urllib.parse.urlencode({'format':'json','formatversion':2,**params})
 req=urllib.request.Request(url,headers={'User-Agent':'JoelyAI/0.2 (local research assistant)'})
 with urllib.request.build_opener(NoRedirect()).open(req,timeout=8) as r:
  raw=r.read(500001)
  if len(raw)>500000: raise ValueError('Research response too large')
  return json.loads(raw)

def research(query):
 hits=api({'action':'query','list':'search','srsearch':query[:300],'srlimit':3}).get('query',{}).get('search',[])
 ids=[str(int(h['pageid'])) for h in hits]
 if not ids: return []
 pages=api({'action':'query','pageids':'|'.join(ids),'prop':'extracts|info','inprop':'url','explaintext':1,'exintro':1,'exchars':3500}).get('query',{}).get('pages',[])
 return [{'title':p['title'],'body':p['extract'],'source':'https://en.wikipedia.org/?curid='+str(int(p['pageid']))} for p in pages if p.get('extract')]

def route(question, memory, online, classify):
 if not online: return 'offline'
 try:
  decision=classify(question,memory).strip().lower()
  return 'research' if decision=='research' else 'local'
 except Exception: return 'local'
