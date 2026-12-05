import unittest
from world import generate,WorldSession
class WorldTests(unittest.TestCase):
    def test_determinism(self):
        self.assertEqual(generate("alpha"),generate("alpha"))
        self.assertNotEqual(generate("alpha"),generate("beta"))
    def test_geography(self):
        for size in range(3,33):
            for seed in range(20):
                g=generate(str(seed),size)
                nodes={r["id"]:r for r in g["regions"]}
                self.assertEqual(len(nodes),size)
                self.assertEqual(len({tuple(r["position"]) for r in nodes.values()}),size)
                adjacency={a:set() for a in nodes}
                for a,b in g["connections"]:
                    x,y=nodes[a]["position"];u,v=nodes[b]["position"]
                    self.assertEqual(abs(x-u)+abs(y-v),1)
                    self.assertTrue(set(nodes[a]["biomes"])&set(nodes[b]["biomes"]))
                    adjacency[a].add(b);adjacency[b].add(a)
                seen=set();todo=[next(iter(nodes))]
                while todo:
                    a=todo.pop()
                    if a not in seen:seen.add(a);todo.extend(adjacency[a]-seen)
                self.assertEqual(seen,set(nodes))
                for a,r in nodes.items():
                    self.assertEqual(len(set(r["biomes"])),3)
                    self.assertIn(r["dominant_biome"],r["biomes"])
                    self.assertLessEqual(len(adjacency[a]),4)
    def test_once(self):
        s=WorldSession();original=s.start("alpha")
        with self.assertRaises(ValueError):s.start("beta")
        self.assertEqual(s.snapshot(),original)
    def test_snapshot_isolation(self):
        s=WorldSession();g=s.start("alpha");g["regions"].clear()
        self.assertEqual(len(s.snapshot()["regions"]),8)
    def test_invalid(self):
        for seed,size in [("",8),("a",2),("a",33),("a",True)]:
            with self.assertRaises(ValueError):generate(seed,size)
if __name__=="__main__":unittest.main()
