import unittest
from score import score


class ScoreTest(unittest.TestCase):
    def setUp(self):
        self.rows = [dict(trial=str(i), stage="tower-100", speed="1", auto_collect="off",
                          duration_s="120", outcome="loss" if i == 1 else "win",
                          sha256=str(i) * 64) for i in range(1, 4)]

    def test_count(self):
        self.assertEqual(score(self.rows), (2, 1, 0))
        self.rows[0]["outcome"] = "unresolved"
        self.assertEqual(score(self.rows), (2, 0, 1))

    def test_incomplete(self):
        with self.assertRaises(ValueError):
            score(self.rows[:2])

    def test_invalid(self):
        for key, value in [("stage", "tower-1"), ("outcome", "crash"), ("trial", "2"),
                           ("duration_s", "nan"), ("sha256", "2"*64), ("speed", "0.5")]:
            with self.subTest(key=key), self.assertRaises(ValueError):
                score([*self.rows[:2], dict(self.rows[2], **{key: value})])
