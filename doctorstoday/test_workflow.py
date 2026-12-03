import unittest,workflow as w
class WorkflowTests(unittest.TestCase):
 def setUp(self):self.c=w.connect(':memory:');self.d=dict(provider=1,procedure='Cleaning',day=w.days()[0],time='14:30',patient='DEMO-001')
 def tearDown(self):self.c.close()
 def test_reconciliation(self):
  ref=w.book(self.c,self.d);r=w.state(self.c)['bookings'][0];self.assertEqual(r['reference'],ref);self.assertEqual(r['provider'],1);self.assertEqual(r['time'],'14:30');self.assertEqual(r['procedure'],'Cleaning')
 def test_conflict(self):
  w.book(self.c,self.d);self.assertRaises(ValueError,w.book,self.c,self.d)
 def test_wrong_procedure(self):self.assertRaises(ValueError,w.book,self.c,{**self.d,'provider':2})
 def test_wrong_date(self):self.assertRaises(ValueError,w.book,self.c,{**self.d,'day':'2023-09-29'})
 def test_real_contact_rejected(self):self.assertRaises(ValueError,w.book,self.c,{**self.d,'patient':'Other'})
