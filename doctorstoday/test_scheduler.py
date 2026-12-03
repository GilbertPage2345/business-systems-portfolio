import unittest,scheduler as s
class Tests(unittest.TestCase):
 def setUp(self):self.c=s.connect(':memory:')
 def tearDown(self):self.c.close()
 def test_booking(self):
  s.book(self.c,1,1,'DEMO');self.assertEqual(len(s.available(self.c,1)),1);self.assertEqual(len(s.available(self.c,2)),2)
 def test_conflict(self):
  s.book(self.c,1,1,'DEMO');self.assertRaises(ValueError,s.book,self.c,1,1,'OTHER')
 def test_wrong_practice(self):self.assertRaises(ValueError,s.book,self.c,2,1,'DEMO')
 def test_duplicate_reference(self):
  s.book(self.c,1,1,'DEMO');self.assertRaises(ValueError,s.book,self.c,2,3,'DEMO')
 def test_blank(self):self.assertRaises(ValueError,s.book,self.c,1,1,' ')
