import io
import sys
import unittest

from rock_paper_scissors_game import parse_args, __version__

class TestParseArgs(unittest.TestCase):
    def test_default(self):
        ns = parse_args([])
        self.assertFalse(getattr(ns, 'cli', False))
        self.assertEqual(getattr(ns, 'verbose', 0), 0)

    def test_short_cli(self):
        ns = parse_args(['-c'])
        self.assertTrue(ns.cli)

    def test_verbose_count(self):
        ns = parse_args(['-v', '-v'])
        self.assertEqual(ns.verbose, 2)

    def test_version_action(self):
        # argparse's version action raises SystemExit after writing to stdout
        saved_stdout = sys.stdout
        try:
            sys.stdout = io.StringIO()
            with self.assertRaises(SystemExit) as cm:
                parse_args(['--version'])
            # exit code 0 indicates normal exit
            self.assertEqual(cm.exception.code, 0)
            output = sys.stdout.getvalue()
            self.assertIn(__version__, output)
        finally:
            sys.stdout = saved_stdout

if __name__ == '__main__':
    unittest.main()
