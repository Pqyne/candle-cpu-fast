import unittest

from benchmark import RunResult, format_markdown, run_benchmark_once


class TestBenchmark(unittest.TestCase):
    def test_mock_run_returns_zero_exit(self):
        res = run_benchmark_once("", threads=4, mock=True)
        self.assertEqual(res.threads, 4)
        self.assertEqual(res.exit_code, 0)
        self.assertGreater(res.elapsed_sec, 0)

    def test_format_markdown_includes_table(self):
        table = format_markdown([RunResult(threads=4, elapsed_sec=1.25, exit_code=0)])
        self.assertIn("RAYON_NUM_THREADS", table)
        self.assertIn("| 4 | 1.250 | 0 |", table)


if __name__ == "__main__":
    unittest.main()
