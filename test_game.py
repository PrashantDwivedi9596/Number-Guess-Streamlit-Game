
import unittest

from game.logic import NumberDetective


class TestNumberDetective(unittest.TestCase):

    def setUp(self):
        self.game = NumberDetective("Easy")

        # Fix the secret number to make tests predictable
        self.game.secret_number = 42

    def test_correct_guess(self):

        result = self.game.submit_guesses([10, 42, 90])

        self.assertTrue(result["won"])
        self.assertEqual(result["closest_guess"], 42)
        self.assertEqual(result["temperature"]["level"], "correct")
        self.assertTrue(self.game.game_over)

    def test_closest_guess_too_low(self):

        result = self.game.submit_guesses([10, 35, 70])

        self.assertEqual(result["closest_guess"], 35)
        self.assertEqual(result["direction"], "too_low")
        self.assertEqual(result["distance"], 7)

    def test_closest_guess_too_high(self):

        result = self.game.submit_guesses([50, 60, 70])

        self.assertEqual(result["closest_guess"], 50)
        self.assertEqual(result["direction"], "too_high")
        self.assertEqual(result["distance"], 8)

    def test_tie_between_closest_guesses(self):

        self.game.secret_number = 50

        result = self.game.submit_guesses([40, 60, 80])

        # First closest guess should be selected
        self.assertEqual(result["closest_guess"], 40)

    def test_invalid_number_of_guesses(self):

        with self.assertRaises(ValueError):
            self.game.submit_guesses([10, 20])

    def test_guess_out_of_range(self):

        with self.assertRaises(ValueError):
            self.game.submit_guesses([10, 20, 101])

    def test_non_integer_guess(self):

        with self.assertRaises(ValueError):
            self.game.submit_guesses([10, 20, 30.5])

    def test_history_tracking(self):

        self.game.submit_guesses([10, 20, 30])

        self.assertEqual(self.game.rounds, 1)
        self.assertEqual(len(self.game.history), 1)

    def test_cannot_play_after_winning(self):

        self.game.submit_guesses([10, 42, 90])

        with self.assertRaises(RuntimeError):
            self.game.submit_guesses([10, 20, 30])

    def test_reset_with_new_difficulty(self):

        self.game.submit_guesses([10, 20, 30])

        self.game.reset("Hard")

        self.assertEqual(self.game.max_number, 1000)
        self.assertEqual(self.game.rounds, 0)
        self.assertEqual(len(self.game.history), 0)
        self.assertFalse(self.game.game_over)


if __name__ == "__main__":
    unittest.main()
