import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from perplexity_key_manager.keys import (load_key, load_key_from_dotenv,
                                         mask_key, validate_key_format)

FAKE = "pplx-" + "A" * 32  # obviously fake fixture, not a real key


class TestValidate(unittest.TestCase):
    def test_plausible_format_ok(self):
        ok, _ = validate_key_format(FAKE)
        self.assertTrue(ok)

    def test_none_and_empty(self):
        self.assertFalse(validate_key_format(None)[0])
        self.assertFalse(validate_key_format("  ")[0])

    def test_wrong_prefix(self):
        self.assertFalse(validate_key_format("sk-" + "A" * 32)[0])

    def test_too_short(self):
        self.assertFalse(validate_key_format("pplx-abc")[0])

    def test_whitespace_rejected(self):
        self.assertFalse(validate_key_format("pplx-" + "A" * 16 + " " + "B" * 16)[0])


class TestMask(unittest.TestCase):
    def test_mask_hides_middle(self):
        masked = mask_key(FAKE)
        self.assertNotIn("A" * 10, masked)
        self.assertTrue(masked.startswith("pplx-"))
        self.assertTrue(masked.endswith("AAAA"))

    def test_mask_none(self):
        self.assertEqual(mask_key(None), "(none)")


class TestLoad(unittest.TestCase):
    def test_env_wins(self):
        self.assertEqual(load_key(env={"PERPLEXITY_API_KEY": FAKE},
                                  dotenv_path="/nonexistent/.env"), FAKE)

    def test_dotenv_parsing(self):
        with TemporaryDirectory() as d:
            p = Path(d) / ".env"
            p.write_text(f'# comment\nOTHER=1\nPERPLEXITY_API_KEY="{FAKE}"\n')
            self.assertEqual(load_key_from_dotenv(p), FAKE)

    def test_missing(self):
        self.assertIsNone(load_key(env={}, dotenv_path="/nonexistent/.env"))


if __name__ == "__main__":
    unittest.main()
