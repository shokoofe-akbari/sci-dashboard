import unittest
from dashboard import render
class DashboardTests(unittest.TestCase):
    def test_escaped_labels_and_schema(self):
        report = {"schema_version":"1.0", "method":"csv_descriptives", "rows":1,
                  "columns":[{"name":"<script>", "kind":"non_numeric", "missing":0,
                              "observed":1, "top":[["<img>", 1]]}]}
        result = render(report)
        self.assertIn("&lt;script&gt;", result)
        self.assertNotIn("<img>", result)
        with self.assertRaises(ValueError):
            render({})
