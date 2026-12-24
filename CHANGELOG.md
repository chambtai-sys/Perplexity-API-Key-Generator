# Changelog

## 2.0.0 — Project P.J rescue #11

### Changed (direction, on purpose)
- The Jules-era version printed a random `pplx-…` string and falsely claimed
  it was a real, free Perplexity API key. Random strings are not issued keys
  and are rejected by the API. That generator and claim are **removed**.
- Transformed into an honest **Perplexity API key manager/client** for a key
  the user obtains from Perplexity's official console.

### Added
- `guide`, `check` (format + optional `--live` verification), and `chat`
  (with offline `--mock`) CLI commands; key masking; env/`.env` loading.
- Official-API client with injectable transport; 401/402 explained clearly.
- Unit tests (network fully mocked), GitHub Actions CI, MIT license,
  CONTRIBUTING, wiki drafts, `.env.example`.

### Preserved
- Repository, Jules-era history, and credit to Jules and Perseu.

## 1.x — Jules era (2025-12-15)
- Original random-string script by `google-labs-jules[bot]` (PR #1).
