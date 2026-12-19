# ReleaseRoster

A runnable vertical slice for event photographers: one shoot-level release, a multi-signer roster, explicit AI-use consent, and a CSV evidence export. The public demo uses fictional data and never sends messages.

## Run

Requires Node 26.15.1 and Python 3.13.

```bash
npm ci
npm run typecheck
npm run test:e2e
npm run build
uv sync --frozen --directory api
uv run --directory api pytest
uv run --directory api uvicorn main:app --reload
```

## Working slice

- Filter signer states; add a validated pending signer; export the roster.
- Responsive event dashboard with loading-free deterministic fixtures, empty states, errors, and demo labeling.
- FastAPI returns the shared event fixture and validates template version, signature evidence, commercial consent, and explicit AI-use choice.
- Static Next.js export works under a GitHub repository base path.

The frontend is hosted on GitHub Pages. The backend is tested source only: no authentication, durable storage, email delivery, e-signature certification, legal templates, AI, or public API hosting.
