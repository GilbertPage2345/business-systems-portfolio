"""Independent synthetic scheduling demo; no connection to DoctorsToday."""
import sqlite3

def connect(path='scheduler.db'):
 c=sqlite3.connect(path); c.row_factory=sqlite3.Row; c.execute('PRAGMA foreign_keys=ON'); c.executescript('''CREATE TABLE IF NOT EXISTS practices(id INTEGER PRIMARY KEY,name TEXT); CREATE TABLE IF NOT EXISTS slots(id INTEGER PRIMARY KEY,practice INTEGER REFERENCES practices(id),label TEXT, UNIQUE(practice,label)); CREATE TABLE IF NOT EXISTS bookings(id INTEGER PRIMARY KEY,slot INTEGER UNIQUE REFERENCES slots(id),reference TEXT UNIQUE); INSERT OR IGNORE INTO practices VALUES(1,'Demo dental'),(2,'Demo primary care'); INSERT OR IGNORE INTO slots VALUES(1,1,'Monday 09:00'),(2,1,'Monday 10:00'),(3,2,'Monday 09:00'),(4,2,'Monday 10:00');'''); return c

def book(c,practice,slot,ref):
 if not ref.strip(): raise ValueError('Reference required')
 with c:
  c.execute('BEGIN IMMEDIATE')
  if not c.execute('SELECT 1 FROM slots WHERE id=? AND practice=?',(slot,practice)).fetchone(): raise ValueError('Slot not in selected practice')
  try: c.execute('INSERT INTO bookings(slot,reference) VALUES(?,?)',(slot,ref.strip()))
  except sqlite3.IntegrityError: raise ValueError('Slot or reference already booked') from None

def available(c,practice):
 return c.execute('SELECT * FROM slots WHERE practice=? AND id NOT IN (SELECT slot FROM bookings)',(practice,)).fetchall()
