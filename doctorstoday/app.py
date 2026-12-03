from http.server import ThreadingHTTPServer,BaseHTTPRequestHandler
from pathlib import Path
from contextlib import closing
import json,workflow as w
class H(BaseHTTPRequestHandler):
 def send(self,data,status=200,kind='application/json'):
  self.send_response(status);self.send_header('Content-Type',kind);self.send_header('Cache-Control','no-store');self.end_headers();self.wfile.write(data if isinstance(data,bytes) else json.dumps(data).encode())
 def do_GET(self):
  if self.path=='/':self.send(Path(__file__).with_name('workflow.html').read_bytes(),kind='text/html; charset=utf-8')
  elif self.path=='/api/state':
   with closing(w.connect()) as c:self.send(w.state(c))
  else:self.send({'error':'Not found'},404)
 def do_POST(self):
  try:
   if self.path!='/api/book':raise ValueError('Unknown action')
   n=int(self.headers.get('Content-Length','0'))
   if not 0<n<10000:raise ValueError('Invalid size')
   d=json.loads(self.rfile.read(n))
   with closing(w.connect()) as c:ref=w.book(c,d);self.send({'reference':ref})
  except (ValueError,KeyError,TypeError):self.send({'error':'Invalid selection or slot already booked. Refresh and try again.'},400)
if __name__=='__main__':ThreadingHTTPServer(('127.0.0.1',8020),H).serve_forever()
