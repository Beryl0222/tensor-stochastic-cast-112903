from pathlib import Path
import json
import unittest

import numpy as np


class ExchangeTests(unittest.TestCase):
    def test_exchange_bundle(self):
        path = Path(__file__).resolve().parents[1] / "inputs" / "exchange.json"
        bundle = json.loads(path.read_text(encoding="utf-8"))
        a, b, _ = bundle["rounds"]
        direction, reverse = a["views"]
        coords = lambda view: [view[1] + i * view[2] for i in range(view[3])]
        self.assertEqual(coords(direction), list(reversed(coords(reverse))))
        left, right, spare = b["views"]
        self.assertEqual(set(coords(left)), set(coords(right)))
        self.assertNotEqual(left[-1], right[-1])
        self.assertFalse(set(coords(right)) & set(coords(spare)))
        self.assertTrue(np.isfinite(bundle["payload"]).all())
