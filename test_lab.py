import unittest
import json
from unittest.mock import patch
import lab

class LabTests(unittest.TestCase):
    def setUp(self):
        self.docs = lab.load("knowledge.json")

    def test_offline_evaluation(self):
        result = lab.evaluate("demo", self.docs, lab.load("cases.json"))
        self.assertEqual((result["passed"], result["total"]), (7, 7))

    def test_unknown_skips_provider(self):
        with patch("lab.gemini") as adapter:
            self.assertTrue(lab.answer("What is the cafeteria menu?", "gemini", self.docs)["abstained"])
            adapter.assert_not_called()

    def test_rejects_unknown_or_missing_ids(self):
        docs = lab.retrieve("label printer queue", self.docs)
        for ids in ([], ["invented"], [False]):
            with self.subTest(ids=ids), self.assertRaises(ValueError):
                lab.check_answer(json.dumps({"answer": "test", "citations": ids, "abstained": False}), docs)

    def test_rejects_malformed_json(self):
        with self.assertRaises(ValueError):
            lab.check_answer("not JSON", self.docs)

    def test_gemini_adapter(self):
        result = {"candidates":[{"content":{"parts":[{"thought": True, "text":"hidden"}, {"text":"{}"}]}}]}
        with patch.dict("os.environ", {"GEMINI_API_KEY":"fake", "GEMINI_MODEL":"test-model"}):
            with patch("lab.request_json", return_value=result) as send:
                self.assertEqual(lab.gemini("test"), "{}")
                url, headers, body = send.call_args.args
                self.assertTrue(url.endswith("/test-model:generateContent"))
                self.assertEqual(headers["x-goog-api-key"], "fake")
                self.assertEqual(body["generationConfig"]["responseMimeType"], "application/json")

    def test_openai_adapter(self):
        result={"status":"completed", "output":[{"type":"message","content":[{"type":"output_text","text":"{}"}]}]}
        with patch.dict("os.environ", {"OPENAI_API_KEY":"fake", "OPENAI_MODEL":"test-model"}):
            with patch("lab.request_json", return_value=result) as send:
                self.assertEqual(lab.openai("test"), "{}")
                url, headers, body = send.call_args.args
                self.assertTrue(url.endswith("/v1/responses"))
                self.assertEqual(headers["Authorization"], "Bearer fake")
                self.assertIs(body["store"], False)

if __name__ == "__main__":
    unittest.main()
