import sqlite3,json,time,os,re
import operations
from http.server import ThreadingHTTPServer,BaseHTTPRequestHandler
from pathlib import Path
DB=os.environ.get('FIELDOPS_DB','queue.sqlite3')
TYPES=['Naturalization (N-400)','Adjustment of status (I-485)','Family petition (I-130)','Employment authorization (I-765)','Other scheduled service']
QUEUES={'S':'Supervisor assistance','A':'Attorney waiting','L':'Interpreter waiting','I':'Interview ready'}
def connect():
 c=sqlite3.connect(DB,timeout=10); c.row_factory=sqlite3.Row;c.execute('PRAGMA foreign_keys=ON');return c
def init(c):
 c.executescript('''CREATE TABLE IF NOT EXISTS appointments(id INTEGER PRIMARY KEY, anumber TEXT UNIQUE NOT NULL, kind TEXT NOT NULL, slot TEXT NOT NULL); CREATE TABLE IF NOT EXISTS tickets(id INTEGER PRIMARY KEY, appointment_id INTEGER UNIQUE REFERENCES appointments(id), category TEXT NOT NULL, original_category TEXT NOT NULL, arrived REAL NOT NULL, checked REAL, completed REAL, note TEXT NOT NULL, status TEXT NOT NULL); CREATE TABLE IF NOT EXISTS events(id INTEGER PRIMARY KEY,ticket_id INTEGER REFERENCES tickets(id),at REAL,actor TEXT,action TEXT,note TEXT);''')
 c.executemany('INSERT OR IGNORE INTO appointments VALUES(?,?,?,?)',[(i+1,f'90000000{i+1}',t,['09:00','09:15','09:30','10:00','10:30'][i]) for i,t in enumerate(TYPES)]);c.commit()
def event(c,i,actor,action,note=''):
 c.execute('INSERT INTO events(ticket_id,at,actor,action,note) VALUES(?,?,?,?,?)',(i,time.time(),actor,action,note))
def act(c,d):
 c.execute('BEGIN IMMEDIATE'); action=d.get('action'); note=str(d.get('note','')).strip()[:1000]; now=time.time()
 if action=='reset':
  c.execute('DELETE FROM events');c.execute('DELETE FROM tickets');c.commit();return
 if action=='register':
  a=str(d.get('anumber','')).strip();q=d.get('category');
  if q not in QUEUES or not re.fullmatch(r'90000000[1-5]',a):raise ValueError('Select a fictional scheduled A-number and queue.')
  if q!='I' and not note:raise ValueError('Describe why assistance or waiting is needed.')
  ap=c.execute('SELECT id,kind,slot FROM appointments WHERE anumber=?',(a,)).fetchone()
  if not ap or ap['kind']!=d.get('kind') or ap['slot']!=d.get('slot'):raise ValueError('Appointment type and original time must match today’s roster.')
  if c.execute('SELECT 1 FROM tickets WHERE appointment_id=?',(ap[0],)).fetchone():raise ValueError('This appointment already has a ticket. Open the existing record.')
  i=c.execute('INSERT INTO tickets(appointment_id,category,original_category,arrived,checked,note,status) VALUES(?,?,?,?,?,?,?)',(ap[0],q,q,now,now if q=='I' else None,note,'Waiting')).lastrowid;event(c,i,'Reception','Arrival registered',note)
 else:
  i=int(d.get('id',0));r=c.execute('SELECT * FROM tickets WHERE id=?',(i,)).fetchone()
  if not r or r['status']=='Completed':raise ValueError('No active ticket.')
  if action=='note':
   if not note:raise ValueError('Enter a note.')
   event(c,i,'Reception','Note added',note)
  elif action=='resolve' and r['category']!='I' and r['status']=='Waiting':
   event(c,i,'Supervisor' if r['category']=='S' else 'Reception','Waiting requirement resolved');c.execute("UPDATE tickets SET category='I',checked=?,status='Waiting' WHERE id=?",(now,i));event(c,i,'Reception','Formal check-in / transferred to interview queue')
  elif action=='start' and r['category']=='I' and r['status']=='Waiting':
   c.execute("UPDATE tickets SET status='In service' WHERE id=?",(i,));event(c,i,'Officer','Interview started')
  elif action=='complete' and r['status']=='In service':
   c.execute("UPDATE tickets SET status='Completed',completed=? WHERE id=?",(now,i));event(c,i,'Officer','Interview completed')
  else:raise ValueError('Action blocked: resolve waiting requirements before interview.')
 c.commit()
def snapshot(c):
 return {'appointments':[dict(r) for r in c.execute('SELECT * FROM appointments')],'tickets':[dict(r) for r in c.execute('SELECT t.*,a.anumber,a.kind,a.slot FROM tickets t JOIN appointments a ON a.id=t.appointment_id ORDER BY arrived')],'events':[dict(r) for r in c.execute('SELECT * FROM events ORDER BY id DESC')],'now':time.time()}
class Handler(BaseHTTPRequestHandler):
 def send(self,status,body,kind):
  self.send_response(status);self.send_header('Content-Type',kind);self.send_header('Cache-Control','no-store');self.end_headers();self.wfile.write(body)
 def do_GET(self):
  if self.path=='/api/state':
   with connect() as c:self.send(200,json.dumps(snapshot(c)).encode(),'application/json')
  elif self.path=='/api/operations':
   with connect() as c:self.send(200,json.dumps({'metrics':operations.metrics(snapshot(c)),'forecast':operations.forecast()}).encode(),'application/json')
  elif self.path=='/operations.html':self.send(200,Path(__file__).with_name('operations.html').read_bytes(),'text/html; charset=utf-8')
  elif self.path=='/impact.html':self.send(200,Path(__file__).with_name('impact.html').read_bytes(),'text/html; charset=utf-8')
  elif self.path=='/':self.send(200,Path(__file__).with_name('fieldops.html').read_bytes(),'text/html; charset=utf-8')
  else:self.send(404,b'Not found','text/plain')
 def do_POST(self):
  if self.path!='/api/action' or self.headers.get('Content-Type')!='application/json':return self.send(400,b'Invalid request','text/plain')
  try:
   n=int(self.headers.get('Content-Length',0));assert 0<n<10000
   d=json.loads(self.rfile.read(n));
   with connect() as c:act(c,d);out=snapshot(c)
   self.send(200,json.dumps(out).encode(),'application/json')
  except (ValueError,TypeError,AssertionError,sqlite3.IntegrityError) as e:self.send(400,json.dumps({'error':str(e)}).encode(),'application/json')
if __name__=='__main__':
 with connect() as c:init(c)
 print('FieldOps queue: http://127.0.0.1:8030');ThreadingHTTPServer(('127.0.0.1',8030),Handler).serve_forever()
