# Product plan

## ICP, JTBD, MVP
ICP: independent event/commercial shooters managing 20–200 subjects per shoot. JTBD: “Before wrap, show me who signed the current terms, what each person allowed, and which assets involve them.” MVP: event creation, versioned template, public signer flow, explicit use choices, live exception roster, evidence export, and basic asset counts.

## Data model
`Studio` owns `Event`; `Event` pins a `TemplateVersion`; `Subject` creates a `ReleaseResponse` with granular `ConsentGrant`s, signature evidence, and timestamps; `AssetSubjectLink` maps releases to deliverables; append-only `AuditEvent`s capture changes. Production must encrypt PII, minimize retention, and separate template content from legal approval metadata.

## Economics and validation
$19/event offers a clean concierge test; annual plans only follow recurring use. Gross margin should be high, but counsel, platform approval, support, identity verification, and secure storage can dominate early costs. Target six paid pilots out of 15 observed shoots; track closeout minutes, missing releases at wrap, ambiguous consent rate, evidence exports, and repeat intent.

## AI/model strategy
No model is needed for the core workflow. Later, optional classification may flag clause/template mismatches or suggest asset links, but humans approve every rights decision. Never generate legal clauses without provenance and counsel review; log model/version and abstain on uncertainty.

## Moat, risks, roadmap
Moat can emerge from trusted platform approvals, counsel-reviewed version provenance, workflow history, and rights metadata integrations—not QR codes. Risks: price ceiling, incumbent parity, legal liability, PII/security, stock-platform rejection, and CRM bundling.

- **0–30 days:** observe 15 shoots; concierge closeout; test $19 deposits; secure counsel review.
- **31–60 days:** authenticated pilot, encrypted storage, append-only audit events, signed evidence exports, deletion controls.
- **61–90 days:** five repeat studios, asset linking, buyer-specific export, platform approval discovery, compliance-update willingness test.
