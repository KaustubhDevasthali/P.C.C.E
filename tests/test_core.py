import unittest
from pathlib import Path
from pcce.core import Catalogue, Component, Rule

class Tests(unittest.TestCase):
    def setUp(self):
        self.c = Catalogue.load(Path(__file__).resolve().parents[1]/'samples/catalogue.json')
    def test_valid(self):
        r=self.c.validate({'controller-b':1,'io':6,'bacnet':1},{'power':150})
        self.assertTrue(r['valid']); self.assertEqual(r['totals'],{'cost':68000,'power':132,'width':9})
    def test_requires(self):
        self.assertFalse(self.c.validate({'bacnet':1},{})['valid'])
    def test_excludes(self):
        self.assertFalse(self.c.validate({'controller-a':1,'controller-b':1},{})['valid'])
    def test_limits(self):
        self.assertFalse(self.c.validate({'io':2},{'power':23})['valid'])
        self.assertTrue(self.c.validate({'io':2},{'power':24})['valid'])
    def test_order(self):
        self.assertEqual(self.c.validate({'io':2,'bacnet':1},{'width':1,'power':1}),self.c.validate({'bacnet':1,'io':2},{'power':1,'width':1}))
    def test_invalid_quantity(self):
        for q in (0,-1,True,1.5):
            with self.assertRaises(ValueError): self.c.validate({'io':q},{})
    def test_unknown(self):
        with self.assertRaises(ValueError): self.c.validate({'unknown':1},{})
    def test_bad_catalogue(self):
        c=Component('a','x',1,1,1)
        with self.assertRaises(ValueError): Catalogue([c,c],[])
        with self.assertRaises(ValueError): Catalogue([c],[Rule('requires','a','b')])
