# FAQ

## Can this generate a free Perplexity API key for me?
No — and neither can any other script. Only Perplexity issues keys, from
<https://console.perplexity.ai>. A random `pplx-…` string is not a key and
will get `401 Unauthorized`.

## Then why is the repo still called "…Key-Generator"?
History. It is the original Jules-era repo, rescued in place (Project P.J)
with its history and credit preserved. The name stays; the false claim goes.
The tool itself is now a key *manager/client*.

## Is the API free?
Creating a key is free; using the API is prepaid with credits. A Perplexity
Pro subscription does not include API credits. See <https://docs.perplexity.ai>.

## `check` says OK but chat fails?
Format ≠ validity. Run `check --live`: `401` means Perplexity rejected the
key (not issued/revoked/mistyped); `402` means the project needs credits.

## Where should I store my key?
Environment variable or secret manager. Locally, a git-ignored `.env` is
acceptable. Never in code, git, screenshots, or chat. Rotate/revoke in the
console if it leaks.

## Does mock mode need a key or network?
Neither. `python main.py chat --mock "hello"` is a fully offline demo.
