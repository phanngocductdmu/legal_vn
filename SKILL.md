---
name: legal-vn
description: >-
  Audit software codebases (Web, SaaS, Mobile, E-commerce, AI, Community platforms)
  for Vietnamese digital legal compliance and draft/synchronize accurate Terms of Service,
  Privacy Policy, Cookie Policy, Account Deletion Policy, Community Guidelines, and
  Submission Policies against verified source code. Use when asked to review legal
  compliance in Vietnam, audit consent/deletion/data flows, or generate/update legal
  policies for any software project.
---

# Legal VN — Software Legal Compliance & Policy Generator

Perform a codebase-first Vietnamese legal compliance audit and produce accurate, synchronized legal policy drafts for **any** software system (SaaS, web app, mobile app, marketplace/launchpad, AI tool, or community platform).

> **Rule of Evidence:** Never invent features, third-party processors, legal entity details, or statutory interpretations. Mark every technical finding as `VERIFIED` / `PARTIALLY VERIFIED` / `MISSING`, mark unconfirmed business details as `[CẦN CHỦ SỞ HỮU BỔ SUNG]`, and mark legal classifications requiring counsel as `NEEDS_LEGAL_REVIEW`.

---

## Workflow (5 Phases)

### Phase 1: Codebase & System Data Inventory
Scan the target project's actual repositories/folders (Frontend, Backend, Mobile, Database schemas/migrations, Docker/env examples, third-party SDKs):
1. Identify all user-data entry points: registration/login (Email/Password, OTP, Phone, Google/GitHub/Apple/Facebook OAuth), profile fields, sensitive data (`CCCD`/e-KYC, biometrics, location), UGC (posts, comments, uploads, reviews), telemetry/analytics, AI prompts/inputs, payment/order tables, consent logs, and account deletion endpoints/jobs.
2. Identify real storage & external processors present in code/configs (e.g., PostgreSQL/MySQL/MongoDB, Redis, S3/Cloudflare R2, SMTP/Resend/SendGrid, payment gateways, LLM APIs, Sentry/GA4).
3. Produce `01_SYSTEM_DATA_INVENTORY.md` using [01_SYSTEM_DATA_INVENTORY_TEMPLATE.md](./templates/01_SYSTEM_DATA_INVENTORY_TEMPLATE.md).

### Phase 2: Business Model Assessment & Statutory Mapping
1. Classify how the target software operates based strictly on implemented code:
   - Single-vendor SaaS / B2B processor vs. direct online sales vs. intermediary marketplace vs. product showcase/referral.
   - Free vs. subscription vs. one-time payment vs. virtual credits/in-app coins vs. C2C/B2C transactions.
   - Mobile App Store / Google Play distribution, UGC/community features, or AI processing features.
2. Read [VIETNAM_DIGITAL_LAWS_REFERENCE.md](./references/VIETNAM_DIGITAL_LAWS_REFERENCE.md) and map applicable Vietnamese laws & decrees (`Luật 91/2025/QH15` + `NĐ 356/2025/NĐ-CP`, `Luật 122/2025/QH15`, `Luật 116/2025/QH15` + `NĐ 147/2024/NĐ-CP`, `Luật 71/2025/QH15`, `Luật 19/2023/QH15`).
3. Produce `02_BUSINESS_MODEL_ASSESSMENT.md` using [02_BUSINESS_MODEL_ASSESSMENT_TEMPLATE.md](./templates/02_BUSINESS_MODEL_ASSESSMENT_TEMPLATE.md) and `03_LEGAL_RESEARCH.md` using [03_LEGAL_RESEARCH_TEMPLATE.md](./templates/03_LEGAL_RESEARCH_TEMPLATE.md).

### Phase 3: Technical-Legal Compliance & Security Check
Inspect the codebase against [LEGAL_SECURITY_CHECKLIST.md](./references/LEGAL_SECURITY_CHECKLIST.md):
1. **Explicit Consent Gate & FE-BE Wiring:** Sign-up/login across **all** entry points (Password, Email OTP, OAuth pages/modals, and auto-triggered native prompts like Google One Tap) blocks or requires explicit Terms & Privacy acceptance; optional consents are separated; verify Frontend actually calls the Consent API (after login & OAuth callback) and exposes a Settings UI to inspect consent history and withdraw optional consents.
2. **Right to Erasure & Store Rules:** User-accessible account deletion flow exists, cleanly handles foreign keys in transactions, defines statutory retention carve-outs, verifies **every** sign-in handler (Password + OTP + all OAuth providers) cancels any pending deletion schedule, and meets Mobile App Store / Google Play requirements when mobile apps exist.
3. **Minors, Sensitive Data & B2B Separation:** Verify minimum age consistency (`{{MIN_AGE}}`, e.g. 16+ or 18+) across FE/BE/docs, strict controls on e-KYC/biometrics/location, and B2B tenant/DPA boundaries where applicable.
4. **Access Control & Security Alignment:** IDOR ownership checks, SSRF protection on user URLs, XSS sanitization on UGC/Markdown/JSON-LD, webhook HMAC verification, rate limiting, and zero secret leaks in logs/reports.
5. If authorized by the user to fix technical gaps, implement the fixes cleanly and run the project's build/typecheck/tests before moving to Phase 4.

### Phase 4: Draft & Synchronize Policy Documents
Create or update tailored policy documents in the target project's legal docs directory (e.g., `docs/legal/`) and optionally sync UI legal pages (`/terms`, `/privacy`, `/cookies`, etc.) using the parameterized templates in `./templates/`:
- [TERMS_OF_SERVICE_TEMPLATE.md](./templates/TERMS_OF_SERVICE_TEMPLATE.md)
- [PRIVACY_POLICY_TEMPLATE.md](./templates/PRIVACY_POLICY_TEMPLATE.md)
- [COOKIE_POLICY_TEMPLATE.md](./templates/COOKIE_POLICY_TEMPLATE.md)
- [ACCOUNT_DELETION_POLICY_TEMPLATE.md](./templates/ACCOUNT_DELETION_POLICY_TEMPLATE.md)
- [COMMUNITY_GUIDELINES_TEMPLATE.md](./templates/COMMUNITY_GUIDELINES_TEMPLATE.md) *(include only if the software has UGC/comments/community)*
- [CONTENT_SUBMISSION_POLICY_TEMPLATE.md](./templates/CONTENT_SUBMISSION_POLICY_TEMPLATE.md) *(include only if users/vendors publish apps, products, listings, or media)*

Rules when filling templates:
- Replace all `{{...}}` placeholders with verified facts from the target project.
- Remove conditional clauses like `[NẾU CÓ ...]` that do NOT exist in the software (e.g., omit virtual credits if there are no coins/credits; omit marketplace clauses for a single-vendor SaaS).
- Avoid illegal absolute liability waivers forbidden under Vietnamese consumer/civil law.
- Keep `[CẦN CHỦ SỞ HỮU BỔ SUNG]` wherever legal entity name, tax code, headquarters address, or DPO email is not explicitly present in the repo.

### Phase 5: Automated Validation & Final Summary Report
1. Produce `FINAL_LEGAL_POLICY_REPORT.md` from [FINAL_LEGAL_POLICY_REPORT_TEMPLATE.md](./templates/FINAL_LEGAL_POLICY_REPORT_TEMPLATE.md).
2. Run the validation script [validate_legal_docs.py](./scripts/validate_legal_docs.py) on the generated legal directory to verify all required documents exist, zero `{{...}}` placeholders remain, and zero credentials/tokens leaked:
   ```bash
   python ./scripts/validate_legal_docs.py <target_legal_dir>
   ```
3. Verify every route/endpoint/table cited in the legal documents actually exists in the target codebase before concluding.
