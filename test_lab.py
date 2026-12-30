import unittest

from app import app, model
from nlp_model import LABELS, analyze, load_rows


class LabTests(unittest.TestCase):
    def test_dataset_balance(self):
        rows = load_rows()
        self.assertEqual(len(rows), 30)
        for label in LABELS:
            self.assertEqual(sum(r["genre"] == label for r in rows), 10)
        self.assertEqual(len({r["id"] for r in rows}), 30)

    def test_prediction(self):
        result = analyze(model, "Where can students find a quiet place to study?")
        self.assertIn(result["label"], LABELS)
        self.assertEqual(len(result["scores"]), 3)

    def test_pages(self):
        with app.test_client() as client:
            for path in ["/", "/dataset", "/dataset?genre=satire", "/results", "/static/lab.css"]:
                with client.get(path) as response:
                    self.assertEqual(response.status_code, 200, path)
            response = client.post("/analyzer", data={"text": "Where can I study?"})
            self.assertEqual(response.status_code, 200)
            self.assertIn(b"Predicted category", response.data)
            for path in ["/analysis", "/corpus", "/evaluation", "/guide", "/references"]:
                with client.get(path) as response:
                    self.assertEqual(response.status_code, 200, path)
            with client.get("/corpus?style=Humor%20Lab") as response:
                self.assertIn(b"HL-01", response.data)


if __name__ == "__main__":
    unittest.main()
