# Getting Started

Requires Python 3.10+. No dependencies.

```bash
git clone https://github.com/chambtai-sys/Perplexity-API-Key-Generator.git
cd Perplexity-API-Key-Generator
python main.py guide                 # how to get a REAL key
python main.py chat --mock "hello"   # offline demo, no key needed
```

## Get your own key

1. Sign in at <https://console.perplexity.ai>, create/select a project.
2. **API Keys → Generate API Key**; copy it immediately (shown once).
3. Add API credits under **Billing** (prepaid; Pro ≠ API credits).

## Use it

```bash
export PERPLEXITY_API_KEY='pplx-...'  # Windows: setx PERPLEXITY_API_KEY "pplx-..."
python main.py check                  # masked format check
python main.py check --live           # one real call to verify
python main.py chat "What is the capital of France?"
```

Never commit your key. `.env` is git-ignored if you prefer a local file.
