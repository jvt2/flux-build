"""Flux Build 01 • local simulation. Python 3.10+"""
import json
from pathlib import Path
from http.server import HTTPServer, BaseHTTPRequestHandler
data=json.loads(Path(__file__).with_name('practice.json').read_text(encoding='utf8'))
cases={c['id']:c for c in data['disputes']}
actions={}
class Handler(BaseHTTPRequestHandler):
    def reply(self,value,status=200):
        payload=json.dumps(value,ensure_ascii=False).encode()
        self.send_response(status)
        self.send_header('Content-Type','application/json; charset=utf-8')
        self.send_header('Content-Length',str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)
    def do_GET(self):
        if self.path=='/cases': return self.reply(list(cases.values()))
        case=cases.get(self.path.removeprefix('/cases/'))
        if not case:return self.reply({'error':'unknown case'},404)
        self.reply(dict(case,transactions=[t for t in data['transactions'] if t['customer']==case['customer']],decision=actions.get(case['id'])))
    def do_POST(self):
        cid=self.path.removeprefix('/resolve/')
        if cid not in cases:return self.reply({'error':'unknown case'},404)
        try:
            size=int(self.headers.get('Content-Length',0))
            if not 0<size<=4096:raise ValueError
            obj=json.loads(self.rfile.read(size))
            if not isinstance(obj,dict) or obj.get('action') not in ['refund','explain','ask','escalate'] or not isinstance(obj.get('reason'),str) or not obj['reason'].strip():raise ValueError
            if obj['action']=='refund' and not any(t['id']==obj.get('transaction') and t['customer']==cases[cid]['customer'] and t['status']=='posted' for t in data['transactions']):raise ValueError
        except (ValueError,RecursionError):
            return self.reply({'error':'check action, reason and refund target'},400)
        if cid in actions and actions[cid]!=obj:return self.reply({'error':'case already resolved'},409)
        actions[cid]=obj
        self.reply({'simulated':True,'decision':obj})
if __name__=='__main__':
    print('Flux Build 01 | http://127.0.0.1:8048/cases')
    HTTPServer(('127.0.0.1',8048),Handler).serve_forever()
