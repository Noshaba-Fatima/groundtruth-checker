import unittest

from grounded import EXAMPLES, REFERENCE, check


class GroundingTests(unittest.TestCase):
    def test_examples(self):
        expected = ["supported", "unsupported", "partial"]
        for (_, answer), verdict in zip(EXAMPLES, expected, strict=True):
            with self.subTest(answer=answer):
                self.assertEqual(check(REFERENCE, answer)[0]["verdict"], verdict)

    def test_contradictions_and_evidence(self):
        results = check(
            REFERENCE,
            "Customers can return items within 60 days. "
            "Shipping fees are refundable.",
        )
        self.assertEqual(
            [r["verdict"] for r in results],
            ["contradicted", "contradicted"],
        )
        self.assertEqual(
            results[0]["evidence"],
            "Customers can return items within 30 days.",
        )

    def test_empty_and_multiple_claims(self):
        self.assertEqual(check(REFERENCE, ""), [])
        results = check("", "A gift is included.")
        self.assertEqual(results[0]["verdict"], "unsupported")
        results = check(
            REFERENCE,
            "Customers can return items within 30 days. A gift is included.",
        )
        self.assertEqual(
            [r["verdict"] for r in results],
            ["supported", "unsupported"],
        )


if __name__ == "__main__":
    unittest.main()