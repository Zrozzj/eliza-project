import unittest
import main

class TestEliza(unittest.TestCase):
    def test_i_need(self):
        expected = [t.format("some help") for t in main.rules[r'I need (.*)']]
        self.assertIn(main.respond("I need some help"), expected)

    def test_swap_pronouns(self):
        self.assertEqual(main.swap_pronouns("my mother is here"),
                         "your mother is here")

if __name__ == "__main__":
    unittest.main()
