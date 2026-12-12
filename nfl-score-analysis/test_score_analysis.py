import unittest

import pandas as pd

from score_analysis import clean_games, summarize


class ScoreTests(unittest.TestCase):
    def frame(self, rows):
        return pd.DataFrame(rows, columns=["game_id", "home_score", "away_score"])

    def test_cleaning(self):
        games = clean_games(self.frame([
            (" a ", "24", 17), ("a", 24, 17), ("b", "bad", 10),
            ("c", -1, 10), ("d", 5.5, 6), ("e", 7, 7), ("", 1, 2),
        ]))
        self.assertEqual(list(games["margin"]), [7, 0])

    def test_conflicting_duplicates(self):
        with self.assertRaises(ValueError):
            clean_games(self.frame([("a", 3, 0), ("a", 6, 0)]))

    def test_ties_excluded_from_share(self):
        stats = summarize(clean_games(self.frame([("a", 9, 0), ("b", 7, 7), ("c", 2, 5)])))
        self.assertEqual(stats["Home win share (non-ties)"], "50.0%")
        self.assertEqual(stats["Games decided by 1–8 points"], 1)
        tie = summarize(clean_games(self.frame([("a", 9, 9)])))
        self.assertEqual(tie["Home win share (non-ties)"], "n/a")
