"""Independent reconstruction of documented 2023 booking flow. Synthetic only."""
import sqlite3, uuid
from datetime import date,timedelta
PROVIDERS={1:('Demo Dental A','Dentist','10018'),2:('Demo Dental B','Dentist','10018'),3:('Demo Primary Care','Primary care','10018')}
PROCEDURES={1:['Dental consultation','Cleaning'],2:['Dental consultation'],3:['General consultation']}
TIMES=['%02d:%02d'%(h,m) for h in range(8,19) for m in (0,30)]+['19:00']
def connect(path='workflow.db'):
 c=sqlite3.connect(path);c.row_factory=sqlite3.Row
 c.execute('CREATE TABLE IF NOT EXISTS appointments(reference TEXT PRIMARY KEY, provider INTEGER NOT NULL, procedure TEXT NOT NULL, day TEXT NOT NULL, time TEXT NOT NULL, patient TEXT NOT NULL, source TEXT NOT NULL, status TEXT NOT NULL, UNIQUE(provider,day,time))');return c
def days():return [(date.today()+timedelta(days=i)).isoformat() for i in range(1,8)]
def book(c,d):
 p=int(d['provider']);proc=d['procedure'];day=d['day'];time=d['time'];patient=d['patient']
 if p not in PROVIDERS or proc not in PROCEDURES[p] or day not in days() or time not in TIMES or patient not in ('DEMO-001','DEMO-002','DEMO-003'):raise ValueError('Invalid demo booking selection')
 ref='DT-'+uuid.uuid4().hex[:10].upper()
 try:
  with c:c.execute('INSERT INTO appointments VALUES(?,?,?,?,?,?,?,?)',(ref,p,proc,day,time,patient,'Directory','Booked'))
 except sqlite3.IntegrityError:raise ValueError('Slot already booked; choose another time') from None
 return ref
def state(c):return {'providers':[{'id':i,'name':v[0],'specialty':v[1],'zip':v[2],'procedures':PROCEDURES[i]} for i,v in PROVIDERS.items()],'days':days(),'times':TIMES,'bookings':[dict(r) for r in c.execute('SELECT * FROM appointments ORDER BY rowid DESC')]}
