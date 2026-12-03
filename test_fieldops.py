import unittest,sqlite3
import queue_server as q, operations
class FieldOpsTests(unittest.TestCase):
 def setUp(self):
  self.c=sqlite3.connect(':memory:');self.c.row_factory=sqlite3.Row;q.init(self.c)
 def tearDown(self):self.c.close()
 def register(self,i,category):
  a=q.snapshot(self.c)['appointments'][i];q.act(self.c,dict(action='register',anumber=a['anumber'],kind=a['kind'],slot=a['slot'],category=category,note='Fictional assistance'))
 def test_lifecycles(self):
  for i,category in enumerate('SALI'):
   self.register(i,category);id=i+1
   if category!='I':
    with self.assertRaises(ValueError):q.act(self.c,dict(action='start',id=id))
    self.c.rollback();q.act(self.c,dict(action='resolve',id=id))
   q.act(self.c,dict(action='start',id=id));q.act(self.c,dict(action='complete',id=id))
  state=q.snapshot(self.c);self.assertEqual(len(state['events']),18);self.assertTrue(all(t['status']=='Completed' for t in state['tickets']));self.assertEqual(sum(r['count'] for r in operations.metrics(state)),4)
 def test_roster_mismatch(self):
  with self.assertRaises(ValueError):q.act(self.c,dict(action='register',anumber='900000001',kind=q.TYPES[0],slot='10:00',category='I'))
  self.c.rollback();self.assertFalse(q.snapshot(self.c)['tickets'])
 def test_forecast(self):
  f=operations.forecast();self.assertEqual(len(f['rows']),10);self.assertEqual(f['test_days'],7);self.assertEqual(f['mae'],3.46);self.assertTrue(all(r['backlog']==0 for r in operations.forecast(60)['rows']))
