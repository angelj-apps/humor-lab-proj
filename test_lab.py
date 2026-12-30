import unittest

from app import app, public_source_data
from lexical import TfidfSpace, cosine

class LabTests(unittest.TestCase):
    def test_corpus(self):
        rows = public_source_data()["rows"]
        self.assertEqual(len(rows), 30)
        for source in ("Reddit", "Federalist", "Humor Lab"):
            self.assertEqual(sum(r["source"] == source for r in rows), 10)

    def test_pages(self):
        with app.test_client() as client:
            for path in ("/", "/analysis", "/corpus", "/evaluation", "/guide",
                         "/references", "/static/lab.css", "/favicon.ico"):
                with client.get(path) as response:
                    self.assertEqual(response.status_code, 200, path)
            with client.post("/analysis", data={"text": "campus library"}) as response:
                self.assertEqual(response.status_code, 200)

    def test_similarity(self):
        space = TfidfSpace(["campus library", "campus dining"])
        self.assertAlmostEqual(cosine(space.vectors[0], space.vectors[0]), 1)
        self.assertGreater(cosine(space.vectors[0], space.vectors[1]), 0)
        self.assertEqual(space.transform("unseenword"), {})

if __name__ == "__main__":
    unittest.main()
