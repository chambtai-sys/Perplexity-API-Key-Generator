# Contributing

Thanks for helping! Ground rules:

1. **Honesty first.** This project must never claim to generate, fabricate,
   scrape, share, or bypass Perplexity API keys, credits, or terms. Features
   work only with a key the user obtained from Perplexity themselves.
2. **Never commit a real key** — not in code, tests, docs, or screenshots.
   Use obviously fake fixtures like `pplx-AAAA…` and mock all network calls.
3. **Tests:** `python -m unittest discover -s tests -v` must pass offline.
4. Keep it dependency-free (Python 3.10+ standard library) unless discussed
   in an issue first.
5. Small, focused PRs with a clear description; update CHANGELOG.md and the
   wiki drafts in `docs/wiki/` when behaviour changes.
