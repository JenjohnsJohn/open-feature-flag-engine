import unittest
import app


class Tests(unittest.TestCase):
    def test_examples(self):
        self.assertTrue(app.enabled("x","a",100))
        self.assertTrue(not app.enabled("x","a",0))
        self.assertTrue(app.enabled("x","a",40) == app.enabled("x","a",40))
        self.assertTrue(not app.enabled("x","a",20) or app.enabled("x","a",50))
        with self.assertRaises(ValueError):
            app.enabled("x","a",101)
