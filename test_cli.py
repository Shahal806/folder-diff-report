import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


def run_cli(*args):
    script = Path(__file__).with_name('folder_diff.py')
    return subprocess.run([sys.executable, script, *args], capture_output=True, text=True)


class CommandTests(unittest.TestCase):
    def test_folder_diff_report(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        root = Path(directory.name)
        source, copy = root / 'a', root / 'b'
        source.mkdir()
        result = run_cli(source, copy)
        self.assertEqual(result.returncode, 2)
        self.assertIn('copy folder', result.stderr)
        copy.mkdir()
        self.assertEqual(run_cli(source, copy).returncode, 0)
        (source / 'missing').touch()
        (copy / 'extra').touch()
        (source / 'changed').write_bytes(b'x')
        (copy / 'changed').touch()
        result = run_cli(source, copy)
        self.assertEqual(result.returncode, 1)
        for label in ('MISSING', 'EXTRA', 'SIZE', 'Source files: 2 | Copy files: 2 | Differences: 3'):
            self.assertIn(label, result.stdout)
