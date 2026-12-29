import unittest
import study


class StudyTests(unittest.TestCase):
    def test_report(self):
        import report
        rows = study.analyze()
        report.validate(rows)
        self.assertGreater(len(rows), 0)

    def test_weights(self):
        rows=study.analyze()
        self.assertAlmostEqual(sum(r[2] for r in rows),100)
        self.assertNotIn('Wachovia',[r[0] for r in rows])
