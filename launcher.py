import logging, webbrowser, threading, time, sys
import joely

def main():
 logging.basicConfig(filename=str(joely.ROOT/'launcher.log'),level=logging.INFO,format='%(asctime)s %(message)s')
 try:
  server=joely.ThreadingHTTPServer(('127.0.0.1',8765),joely.Handler)
 except OSError:
  logging.exception('Cannot bind port'); return
 # Keep the server alive independently of browser windows; no Tk dependency.
 threading.Timer(0.5,lambda:webbrowser.open('http://127.0.0.1:8765')).start()
 logging.info('Server started')
 try: server.serve_forever()
 finally: server.server_close()
if __name__=='__main__': main()
