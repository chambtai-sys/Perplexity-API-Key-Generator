"""CLI: manage/check YOUR OWN official Perplexity API key. It generates nothing."""
from __future__ import annotations

import argparse
import getpass
import sys

from .client import PerplexityClient, PerplexityError, mock_chat
from .keys import (ENV_VAR, OFFICIAL_CONSOLE_URL, OFFICIAL_DOCS_URL, load_key,
                   mask_key, validate_key_format)

GUIDE = f"""How to get a real Perplexity API key (only Perplexity can issue one):
  1. Sign in at {OFFICIAL_CONSOLE_URL}
  2. Create/select a project, open "API Keys", click "Generate API Key".
  3. Copy it immediately (shown once) and add API credits under Billing --
     a key without credits cannot call the API. A Perplexity Pro
     subscription does not include API credits.
  4. Store it as an environment variable, never in code or git:
       export {ENV_VAR}='pplx-...'        # macOS/Linux
       setx {ENV_VAR} "pplx-..."          # Windows (new terminal after)
     Or put it in a local .env file (git-ignored). Rotate/revoke keys in
     the console if one ever leaks.
Docs: {OFFICIAL_DOCS_URL}
Note: random 'pplx-...' strings made up by a script are NOT keys and will
be rejected by the API. There is no legitimate 'free keys forever' trick."""


def _resolve_key(args) -> str | None:
    if getattr(args, "key", None):
        return args.key
    return load_key()


def cmd_guide(_args) -> int:
    print(GUIDE)
    return 0


def cmd_check(args) -> int:
    key = _resolve_key(args)
    if not key and sys.stdin.isatty() and not args.no_prompt:
        key = getpass.getpass("Paste your own Perplexity API key (hidden): ").strip() or None
    if not key:
        print(f"No key found. Set {ENV_VAR} or run `guide`.")
        return 2
    ok, reason = validate_key_format(key)
    print(f"Key: {mask_key(key)}")
    print(f"Format: {'OK' if ok else 'INVALID'} -- {reason}")
    if not ok:
        return 1
    if args.live:
        print("Testing against the official API (uses a small amount of credit)...")
        try:
            result = PerplexityClient(key).test_connection()
        except PerplexityError as e:
            print(f"Live check failed: {e}")
            return 1
        print(f"Live check: OK -- Perplexity accepted your key (model: {result.model})")
    else:
        print("Tip: add --live to verify it against the official API.")
    return 0


def cmd_chat(args) -> int:
    prompt = " ".join(args.prompt).strip()
    if args.mock:
        result = mock_chat(prompt, model=args.model)
        print(result.text)
        print(f"(model: {result.model}, mock: yes)")
        return 0
    key = _resolve_key(args)
    if not key:
        print(f"No key found. Set {ENV_VAR}, or try --mock. Run `guide` for help.")
        return 2
    ok, reason = validate_key_format(key)
    if not ok:
        print(f"Key format invalid: {reason}")
        return 1
    try:
        result = PerplexityClient(key).chat(prompt, model=args.model)
    except PerplexityError as e:
        print(f"Error: {e}")
        return 1
    print(result.text)
    if result.citations:
        print("\nSources:")
        for c in result.citations:
            print(f"  - {c}")
    if result.usage:
        print(f"\n(usage: {result.usage})")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="perplexity-key-manager",
        description="Check and use YOUR OWN official Perplexity API key. "
                    "This tool does not generate keys -- only Perplexity can.")
    sub = p.add_subparsers(dest="command", required=True)
    sub.add_parser("guide", help="how to get a real key from Perplexity").set_defaults(fn=cmd_guide)
    c = sub.add_parser("check", help="validate key format (and optionally live-test it)")
    c.add_argument("--key", help="key to check (prefer the env var; shell history risk)")
    c.add_argument("--live", action="store_true", help="make one real API call to verify")
    c.add_argument("--no-prompt", action="store_true", help="never prompt interactively")
    c.set_defaults(fn=cmd_check)
    ch = sub.add_parser("chat", help="ask Perplexity a question with your key")
    ch.add_argument("prompt", nargs="+")
    ch.add_argument("--model", default="perplexity/sonar")
    ch.add_argument("--mock", action="store_true", help="offline demo, no key/network needed")
    ch.add_argument("--key", help="key to use (prefer the env var)")
    ch.set_defaults(fn=cmd_chat)
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return args.fn(args)


if __name__ == "__main__":
    raise SystemExit(main())
