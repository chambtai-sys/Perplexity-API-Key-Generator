import unittest

from perplexity_key_manager.client import (PerplexityClient, PerplexityError,
                                           extract_text, mock_chat)

FAKE = "pplx-" + "B" * 32


def transport_returning(status, body, seen=None):
    def _t(url, headers, payload, timeout):
        if seen is not None:
            seen.update(url=url, headers=headers, payload=payload)
        return status, body
    return _t


class TestClient(unittest.TestCase):
    def test_chat_agent_shape_and_auth_header(self):
        seen = {}
        body = {"output_text": "Paris.", "model": "perplexity/sonar",
                "usage": {"total_tokens": 12}, "citations": ["https://example.com"]}
        client = PerplexityClient(FAKE, transport=transport_returning(200, body, seen))
        result = client.chat("Capital of France?")
        self.assertEqual(result.text, "Paris.")
        self.assertEqual(seen["headers"]["Authorization"], f"Bearer {FAKE}")
        self.assertEqual(seen["payload"]["input"], "Capital of France?")
        self.assertTrue(seen["url"].startswith("https://api.perplexity.ai/"))

    def test_legacy_choices_shape(self):
        body = {"choices": [{"message": {"content": "hello"}}]}
        client = PerplexityClient(FAKE, transport=transport_returning(200, body))
        self.assertEqual(client.chat("hi").text, "hello")

    def test_401_explained_without_leaking_key(self):
        client = PerplexityClient(FAKE, transport=transport_returning(401, {}))
        with self.assertRaises(PerplexityError) as ctx:
            client.chat("hi")
        self.assertIn("401", str(ctx.exception))
        self.assertNotIn(FAKE, str(ctx.exception))

    def test_402_credits(self):
        client = PerplexityClient(FAKE, transport=transport_returning(402, {}))
        with self.assertRaises(PerplexityError) as ctx:
            client.test_connection()
        self.assertIn("credits", str(ctx.exception))

    def test_network_error_wrapped(self):
        def boom(*a):
            raise OSError("dns failed")
        client = PerplexityClient(FAKE, transport=boom)
        with self.assertRaises(PerplexityError):
            client.chat("hi")

    def test_empty_prompt_and_missing_key(self):
        with self.assertRaises(PerplexityError):
            PerplexityClient("")
        client = PerplexityClient(FAKE, transport=transport_returning(200, {}))
        with self.assertRaises(PerplexityError):
            client.chat("   ")

    def test_extract_text_output_array(self):
        data = {"output": [{"content": [{"type": "output_text", "text": "x"}]}]}
        self.assertEqual(extract_text(data), "x")
        self.assertEqual(extract_text({}), "")

    def test_mock_is_labelled_and_offline(self):
        result = mock_chat("What is 2+2?")
        self.assertTrue(result.mock)
        self.assertIn("mock mode", result.text)


if __name__ == "__main__":
    unittest.main()
