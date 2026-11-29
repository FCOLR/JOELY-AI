import threading, webbrowser, urllib.request, tkinter as tk
from tkinter import messagebox
import joely

def main():
    root=tk.Tk(); root.title('JOELY AI v0.3'); root.geometry('460x210')
    try: server=joely.ThreadingHTTPServer(('127.0.0.1',8765),joely.Handler)
    except OSError as e:
        messagebox.showerror('Joely',str(e)); root.destroy(); return
    threading.Thread(target=server.serve_forever,daemon=True).start()
    url='http://127.0.0.1:8765'
    tk.Label(root,text='JOELY AI v0.3',font=('Arial',22)).pack(pady=12)
    status=tk.StringVar(value='Checking Ollama…'); tk.Label(root,textvariable=status,wraplength=430).pack()
    def check():
        try:
            import json
            with urllib.request.urlopen('http://127.0.0.1:11434/api/tags',timeout=2) as r: models=json.load(r)['models']
            status.set('AI ready' if any(m['name']==joely.MODEL for m in models) else 'Install model: ollama pull '+joely.MODEL)
        except Exception: status.set('Install or start Ollama to enable AI.')
    tk.Button(root,text='Open Joely',command=lambda:webbrowser.open(url)).pack(pady=5)
    tk.Button(root,text='Get Ollama',command=lambda:webbrowser.open('https://ollama.com/download')).pack()
    tk.Button(root,text='Check AI engine',command=check).pack()
    root.after(100,check); root.after(200,lambda:webbrowser.open(url))
    root.protocol('WM_DELETE_WINDOW',lambda:(server.shutdown(),server.server_close(),root.destroy()))
    root.mainloop()
if __name__=='__main__': main()
