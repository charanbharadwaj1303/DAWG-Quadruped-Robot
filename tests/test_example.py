"""Tests of the reconstructed example using synthetic inputs."""
import importlib.util
from pathlib import Path
import unittest
spec = importlib.util.spec_from_file_location("example", Path(__file__).resolve().parents[1] / "examples/reconstructed/example.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
class ExampleTests(unittest.TestCase):
    def test_behaviour(self):
        self.assertEqual(m.validate_joints([0, 20], [(-30, 30), (0, 40)]), (0, 20))
        with self.assertRaises(ValueError): m.validate_joints([50], [(-30, 30)])
        with self.assertRaises(ValueError): m.validate_joints([float("nan")], [(-30, 30)])
if __name__ == "__main__":
    unittest.main()
