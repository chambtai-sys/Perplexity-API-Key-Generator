#!/usr/bin/env python3
"""Entry point kept from the original repo -- but 2.0 generates NO keys.

The Jules-era version printed a random ``pplx-...`` string and claimed it
was a real, free key. It was not: only Perplexity can issue keys. This file
now launches the honest key manager CLI (see README.md).
"""
from perplexity_key_manager.cli import main

if __name__ == "__main__":
    raise SystemExit(main())
