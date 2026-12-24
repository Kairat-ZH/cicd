import unittest

from app import health


class TestHealth(unittest.TestCase):
    def test_status_is_ok(self):
        self.assertEqual(health(), {"status": "ok"})


if __name__ == "__main__":
    unittest.main()
