import unittest
import ex1_and_ex2

class RandomSeriesTests(unittest.TestCase):
    def test_count(self):
        min,max,left,right,count,length,seed,one_miss = [1,10,1,9,10,3,1,False]
        count = 5
        out = ex1_and_ex2.random_series(seed, min, max, count, length, left, right, one_miss)
        self.assertEqual(len(out[0]), count)
    def test_missing(self):
        min,max,left,right,count,length,seed,one_miss = [1,10,1,9,3,10,1,True]
        out = ex1_and_ex2.random_series(seed, min, max, count, length, left, right, one_miss)
        self.assertTrue(out[1] == -1)
    def test_miss(self):
        min,max,left,right,count,length,seed,one_miss = [1,10,1,9,10,4,1,True]
        out = ex1_and_ex2.random_series(seed, min, max, count, length, left, right, one_miss)
        values = [3,10,2,5]
        index = 0
        self.assertEqual(out[0], values)
        self.assertEqual(out[1], index)