import io
import os
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from perplexity_key_manager.cli import main

FAKE = "pplx-" + "C" * 32


def run(argv, env=None):
    buf = io.StringIO()
    with patch.dict(os.environ, env or {}, clear=True), redirect_stdout(buf):
        code = main(argv)
    return code, buf.getvalue()


class TestCli(unittest.TestCase):
    def test_guide_points_to_official_console_and_warns(self):
        code, out = run(["guide"])
        self.assertEqual(code, 0)
        self.assertIn("console.perplexity.ai", out)
        self.assertIn("NOT keys", out)

    def test_check_valid_format_masks_key(self):
        code, out = run(["check", "--no-prompt"], env={"PERPLEXITY_API_KEY": FAKE})
        self.assertEqual(code, 0)
        self.assertNotIn(FAKE, out)  # never echo a full key
        self.assertIn("Format: OK", out)

    def test_check_invalid(self):
        code, out = run(["check", "--no-prompt", "--key", "not-a-key"])
        self.assertEqual(code, 1)
        self.assertIn("INVALID", out)

    def test_check_no_key(self):
        code, _ = run(["check", "--no-prompt"])
        self.assertEqual(code, 2)

    def test_chat_mock_needs_no_key(self):
        code, out = run(["chat", "--mock", "hello", "there"])
        self.assertEqual(code, 0)
        self.assertIn("mock mode", out)

    def test_chat_without_key_or_mock(self):
        code, out = run(["chat", "hello"])
        self.assertEqual(code, 2)
        self.assertIn("PERPLEXITY_API_KEY", out)


if __name__ == "__main__":
    unittest.main()
