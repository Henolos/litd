import unittest
from state_replay import replay
def graph():
    return {"entry_id":"e","objectives":["z"],"nodes":[{"id":"e","add_resources":{"key":1}},{"id":"z","add_world":["scar"]}],"edges":[{"from":"e","to":"z","require_resources":{"key":1},"remove_resources":{"key":1},"reward_id":"door","cost_once":True},{"from":"z","to":"e"}]}
class Tests(unittest.TestCase):
    def test_consumption(self):
        r=replay(graph(),[0]);self.assertEqual(r["state"]["resources"],{});self.assertEqual(r["objectives"],{"z"})
    def test_require(self):
        g=graph();g["nodes"][0]={"id":"e"}
        with self.assertRaises(ValueError):replay(g,[0])
    def test_node_once(self):
        self.assertEqual(replay(graph(),[0,1])["state"]["resources"],{})
    def test_cost_once(self):
        g=graph();del g["edges"][0]["require_resources"];self.assertEqual(replay(g,[0,1,0])["state"]["resources"],{})
    def test_world(self):
        self.assertEqual(replay(graph(),[0])["state"]["world"],{"scar"})
    def test_block(self):
        g=graph();g["edges"][0]["block_resources"]={"key":1}
        with self.assertRaises(ValueError):replay(g,[0])
    def test_direction(self):
        with self.assertRaises(ValueError):replay(graph(),[1])
    def test_index(self):
        with self.assertRaises(ValueError):replay(graph(),[True])
    def test_shared_reward(self):
        g=graph();g["nodes"][1].update(reward_id="door",add_resources={"coin":1});self.assertEqual(replay(g,[0])["state"]["resources"],{})
    def test_discovery_gate(self):
        g=graph();g["edges"][0]["require_discoveries"]=["secret"]
        with self.assertRaises(ValueError):replay(g,[0])
        g["nodes"][0]["add_discoveries"]=["secret"];self.assertEqual(replay(g,[0])["objectives"],{"z"})
if __name__=="__main__":unittest.main(verbosity=2)
