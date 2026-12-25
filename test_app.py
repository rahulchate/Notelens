import unittest
from app import search, page

class Tests(unittest.TestCase):
    def test_source(self):
        self.assertEqual(search('Stack LIFO\n\nQueue FIFO','What is fifo?')[0][1],3)
    def test_rank(self):
        self.assertEqual(search('search\nbinary search','binary search')[0][1],2)
    def test_unknown(self):
        self.assertEqual(search('stack','tree'),[])
    def test_empty(self):
        self.assertEqual(search('', 'why'),[])
    def test_limit(self):
        self.assertEqual(len(search('node\n'*5,'node')),3)
    def test_escape(self):
        self.assertNotIn('<script>',page('<script>','script',True))
