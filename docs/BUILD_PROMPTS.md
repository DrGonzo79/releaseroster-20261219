# Phased build prompts

1. **Secure pilot:** Add studio authentication, tenant-scoped Postgres models, encrypted PII, retention/deletion controls, rate limits, CSRF protection, append-only audit events, and migration tests. Threat-model public signing links and never log consent payloads.
2. **Evidence package:** Implement counsel-approved template registry, content hashing, signer intent screens, signature evidence, PDF/CSV assembly, and tamper verification. Test supersession and withdrawn consent; do not claim legal validity from cryptography alone.
3. **Event operations:** Add expiring QR links, staff roles, offline-safe capture, resend flow, closeout exceptions, asset linkage, email/SMS queues, idempotency, and delivery observability.
4. **Validation release:** Run 15 observed shoots and a $19 concierge test before automation. Ship only after security review, counsel review, deletion drills, accessibility audit, load tests, and platform-acceptance research.
