import os
import tempfile
import unittest

import todo


class TodoTest(unittest.TestCase):
    def setUp(self):
        os.chdir(tempfile.mkdtemp())

    def test_added_items_are_listed_in_order(self):
        todo.add("Buy milk")
        todo.add("Call Sam")
        self.assertEqual(todo.lines(), ["1. Buy milk", "2. Call Sam"])


if __name__ == "__main__":
    unittest.main()
