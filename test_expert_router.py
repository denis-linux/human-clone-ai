import unittest
from expert_router import select

class RouterTests(unittest.TestCase):
    def setUp(self):
        self.registry = [
            {"id":"math","keywords":["ricci flow","поток риччи"],"scope":"math","evidence":["paper"],"status":"seed"},
            {"id":"sys","keywords":["linux"],"scope":"systems","evidence":[],"status":"fixture"}]
    def test_select(self):
        self.assertEqual(select("Explain Ricci flow", self.registry)["candidates"][0]["expert_id"],"math")
    def test_russian(self):
        self.assertEqual(select("Что такое поток Риччи?", self.registry)["decision"],"selected")
    def test_abstain(self):
        self.assertEqual(select("cooking", self.registry)["decision"],"abstain")
    def test_tie(self):
        self.assertEqual(select("Linux Ricci flow", self.registry)["decision"],"ambiguous")
    def test_partial(self):
        self.assertEqual(select("linuxish", self.registry)["decision"],"abstain")
    def test_provenance(self):
        self.assertEqual(select("Ricci flow",self.registry)["candidates"][0]["evidence"],["paper"])

if __name__ == "__main__":
    unittest.main()
