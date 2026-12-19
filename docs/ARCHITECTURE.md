# Architecture

The static Next.js UI reads the same explicit JSON fixture as FastAPI. The frontend demonstrates roster filtering, validated signer intake, and client-side CSV export; FastAPI owns the real domain operation: release completeness validation and deterministic evidence IDs.

Production boundary: browser → authenticated API → Postgres with row-level studio tenancy and append-only audit events → encrypted object storage for signed artifacts. Use a queue for email/SMS and PDF assembly. A template registry pins content hash, jurisdiction, counsel approval, effective date, and supersession. Observability must include request IDs, event-closeout latency, signing failures, export failures, queue lag, and security audit events without logging PII or release contents.

GitHub Pages hosts only the static demo. The Python service is tested locally and in CI, not deployed.
