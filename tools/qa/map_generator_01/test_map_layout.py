import unittest
from copy import deepcopy
from map_layout import layout
from region import generate_region
class LayoutTests(unittest.TestCase):
    def check_graph(self,g):
        before=deepcopy(g);r=layout(g);self.assertEqual(g,before)
        self.assertEqual(r,layout(g))
        self.assertEqual(set(r["routes"]),{tuple(sorted((e["from"],e["to"]))) for e in g["edges"]})
        for (a,b),path in r["routes"].items():
            self.assertEqual(path[0],r["positions"][a]);self.assertEqual(path[-1],r["positions"][b])
            for x,y in path[1:-1]:
                for n,(xx,yy) in r["positions"].items():
                    if n not in (a,b):self.assertFalse(xx-2<=x<=xx+2 and yy-1<=y<=yy+2)
    def test_regions(self):
        for i in range(20):self.check_graph(generate_region(str(i),"region-01","dep-01",[])["graph"])
    def test_large(self):
        for n in (15,60,80,120,150):
            ids=[str(i) for i in range(n)]
            self.check_graph({"nodes":[{"id":i} for i in ids],"edges":[{"from":ids[i],"to":ids[i+1]} for i in range(n-1)]+[{"from":ids[i],"to":ids[i+7]} for i in range(0,n-7,5)]})
