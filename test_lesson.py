import unittest
from lesson import reply

class LessonTests(unittest.TestCase):
    def test_secant(self):
        self.assertIn("= 3.", reply("h=1"))
        self.assertIn("= 21/10.", reply("h=0.1"))
        self.assertIn("= 19/10.", reply("h=-1/10"))
    def test_invalid(self):
        self.assertIn("undefined", reply("h=0"))
        self.assertIn("valid", reply("h=1/0"))
    def test_feedback(self):
        self.assertIn("Correct", reply("answer 5/2"))
        self.assertIn("Not quite", reply("answer 2"))
        self.assertIn("secant slope?", reply("quiz"))

if __name__ == "__main__":
    unittest.main()
