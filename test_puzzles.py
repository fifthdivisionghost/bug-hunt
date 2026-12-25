import unittest
from unittest.mock import patch

import main
import puzzles


class PuzzleTests(unittest.TestCase):
    def test_every_puzzle_is_really_broken(self):
        for puzzle in puzzles.PUZZLES:
            with self.subTest(title=puzzle["title"]):
                self.assertTrue(puzzles.failures(puzzle, puzzle["code"]))

    def test_every_fix_works(self):
        for puzzle in puzzles.PUZZLES:
            with self.subTest(title=puzzle["title"]):
                self.assertEqual(puzzles.failures(puzzle, puzzles.fixed_code(puzzle)), [])

    def test_fix_leaves_the_puzzle_alone(self):
        before = list(puzzles.PUZZLES[0]["code"])
        puzzles.fixed_code(puzzles.PUZZLES[0])
        self.assertEqual(puzzles.PUZZLES[0]["code"], before)

    @patch("builtins.print")
    def test_scoring(self, _):
        puzzle = puzzles.PUZZLES[0]
        for answers, points in ((["2"], 2), (["x", "99", "1", "2"], 1), (["1", "3"], 0)):
            with self.subTest(answers=answers), patch("builtins.input", side_effect=answers):
                self.assertEqual(main.play(puzzle), points)


if __name__ == "__main__":
    unittest.main()
