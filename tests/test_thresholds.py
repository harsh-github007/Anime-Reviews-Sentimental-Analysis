"""Pure threshold checks. No model weights or review downloads required."""
import importlib.util
import itertools
from pathlib import Path
import unittest

path = Path(__file__).resolve().parents[1] / "src/animesent/thresholds.py"
spec = importlib.util.spec_from_file_location("thresholds", path)
rules = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rules)


class ThresholdTests(unittest.TestCase):
    def test_against_exhaustive_oracle(self):
        scores = [0, 0.1, 0.1, 0.2, 0.9, 1]
        for labels in itertools.product((0, 1), repeat=len(scores)):
            if len(set(labels)) < 2:
                continue

            def objective(cut):
                return sum(labels.count(1 - y) for x, y in zip(scores, labels)
                           if (x > cut) == y)

            candidates = [-1] + scores
            expected = max(candidates, key=lambda x: (objective(x), x))
            self.assertEqual(rules.best_cut(scores, labels), expected)

    def test_invalid_scores(self):
        for scores, labels in [([], []), ([1], [0]), ([0], [0, 1]), ([0, float("nan")], [1, 0])]:
            with self.assertRaises(ValueError):
                rules.best_cut(scores, labels)

    def test_calibrator_sees_only_training_titles(self):
        seen = []

        def calibrate(text, y, titles):
            seen.append((text, y, titles))
            return [0.1, 0.7] if titles[0] == "B" else None

        splits = [([2, 3], [0, 1]), ([0, 1], [2, 3])]
        result = rules.nested_predictions("abcd", [0, 1, 1, 0], "AABB", splits,
                                          [0.2, 0.5, 0.7, 0.1], calibrate)
        self.assertEqual(seen, [(["c", "d"], [1, 0], ["B", "B"]),
                                (["a", "b"], [0, 1], ["A", "A"])])
        self.assertEqual(result, ([0, 0, 1, 0], 1))

    def test_invalid_holdout(self):
        for splits in [[], [([0], [1])], [([0], [2]), ([0], [2])]]:
            with self.assertRaises(ValueError):
                rules.nested_predictions("abc", [0, 1, 0], "AAB", splits, [0.5] * 3, lambda *_: None)


if __name__ == "__main__":
    unittest.main()
