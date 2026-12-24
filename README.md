# Perplexity API Key Manager 2.0 🔑

**Check and use your OWN official Perplexity API key — honestly.**

> ⚠️ **This tool does not generate API keys, and no script can.** Only
> Perplexity can issue a key for its API. Anyone promising "free Perplexity
> API keys forever" is selling you a random string that the API will reject.

![CLI mock run](docs/screenshots/cli-mock.png)

## Why 2.0 changed direction (please read)

This repo began in the Jules era (see *History* below) as
"Perplexity-API-Key-Generator", described as *"Generate Perplexity API keys
for free. forever."* What it actually did was print a random
`pplx-<32 random characters>` string — and its README claimed *"the
generated keys are real Perplexity.ai API keys and will work."*

That claim was false. A made-up string was never issued by Perplexity, has
no account, no credits, and no permissions behind it, so the API rejects it
with `401 Unauthorized`. There is no legitimate way to mint someone else's
API keys locally, and this project will not pretend otherwise or help abuse
Perplexity's service or terms.

So Project P.J rescue #11 transformed it into the legitimate tool it should
have been: a small, dependency-free **key manager + client for a key you
obtained yourself** from Perplexity's official console. The repo name and
history are preserved; the false promise is not.

## What it does

- `guide` — step-by-step: where to create a real key, credits, safe storage
- `check` — validate your key's *format* (masked display, never echoed),
  optionally `--live` to verify it with one real API call
- `chat "..."` — ask Perplexity a question with your key
  (official API, `perplexity/sonar` by default), with citations/usage shown
- `chat --mock "..."` — offline demo, no key and no network needed
- Loads the key from `PERPLEXITY_API_KEY` or a git-ignored local `.env`
- Clear errors: `401` = key rejected, `402` = project needs API credits
- Zero dependencies (Python 3.10+ standard library only), fully mocked tests

## Quick start

```bash
git clone https://github.com/chambtai-sys/Perplexity-API-Key-Generator.git
cd Perplexity-API-Key-Generator

python main.py guide                 # how to get a REAL key
python main.py chat --mock "hello"   # offline demo, no key needed

export PERPLEXITY_API_KEY='pplx-...' # your own key from console.perplexity.ai
python main.py check                 # format check (key stays masked)
python main.py check --live          # verify against the official API
python main.py chat "What is the capital of France?"
```

## Getting a real key

1. Sign in at <https://console.perplexity.ai>, create/select a project.
2. Open **API Keys** → **Generate API Key**, copy it immediately (shown once).
3. Add API credits under **Billing** — the API is prepaid, and a Perplexity
   Pro subscription does **not** include API credits.
4. Store the key in an environment variable or secret manager — never in
   code, git, screenshots, or chat. Rotate/revoke it in the console if it
   ever leaks. Docs: <https://docs.perplexity.ai>

## Security notes

- This tool never prints, logs, or stores your full key; `check` shows only
  a masked form (`pplx-••••••••AB12`).
- Prefer the environment variable over `--key` (shell history).
- `.env` is git-ignored; `.env.example` contains only a placeholder.

## Development

```bash
python -m unittest discover -s tests -v   # network fully mocked
```

## History & credits

- Original Jules-era version by **Jules** (Google Labs' coding agent,
  `google-labs-jules[bot]`, PR #1, 2025-12-15) for **Perseu**
  ([@chambtai-sys](https://github.com/chambtai-sys)) — history preserved in
  this repo, with thanks. 🖐😌 *Peace, Jules.*
- **2.0 (Project P.J rescue #11):** honest transformation into a key
  manager/client, tests, CI, wiki. The random-key generator and its false
  "real free keys" claim were removed on purpose, as explained above.
- Not affiliated with Perplexity. "Perplexity" is a trademark of its owner.

## License

[MIT](LICENSE)
