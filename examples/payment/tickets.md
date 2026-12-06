# D4 Work Breakdown

## D4-T-78479C2E — [SYS-PAY.CNT-API] Implement Payment Gateway API
**Ticket ID:** `D4-T-78479C2E`
**Type:** Epic
**Status:** active
**Traceability:** `SYS-PAY.CNT-API`
**Standards:** PCI-DSS v4.0
**Required annotation:** `@arch-id: SYS-PAY.CNT-API`
**Acceptance criteria:**
- [ ] Implement the behaviour described above.
- [ ] Add `@arch-id: SYS-PAY.CNT-API` to the implementation.
- [ ] Add a test referencing the ID.
- [ ] Replace `D4-T-78479C2E` with the tracker ticket ID in `plan_refs` when filed.

## D4-T-66D64BF2 — [SYS-PAY.CNT-CACHE] Implement Payment Cache
**Ticket ID:** `D4-T-66D64BF2`
**Type:** Epic
**Status:** active
**Traceability:** `SYS-PAY.CNT-CACHE`
**Required annotation:** `@arch-id: SYS-PAY.CNT-CACHE`
**Acceptance criteria:**
- [ ] Implement the behaviour described above.
- [ ] Add `@arch-id: SYS-PAY.CNT-CACHE` to the implementation.
- [ ] Add a test referencing the ID.
- [ ] Replace `D4-T-66D64BF2` with the tracker ticket ID in `plan_refs` when filed.

## D4-T-0A7E77CD — [SYS-PAY.CNT-EVENTS] Implement Payment Event Bus
**Ticket ID:** `D4-T-0A7E77CD`
**Type:** Epic
**Status:** active
**Traceability:** `SYS-PAY.CNT-EVENTS`
**Required annotation:** `@arch-id: SYS-PAY.CNT-EVENTS`
**Acceptance criteria:**
- [ ] Implement the behaviour described above.
- [ ] Add `@arch-id: SYS-PAY.CNT-EVENTS` to the implementation.
- [ ] Add a test referencing the ID.
- [ ] Replace `D4-T-0A7E77CD` with the tracker ticket ID in `plan_refs` when filed.

## D4-T-82ACBEA9 — [SYS-PAY.CNT-LEDGER] Implement Double-Entry Ledger
**Ticket ID:** `D4-T-82ACBEA9`
**Type:** Epic
**Status:** active
**Traceability:** `SYS-PAY.CNT-LEDGER`
**Standards:** ACID, SOC2
**Required annotation:** `@arch-id: SYS-PAY.CNT-LEDGER`
**Acceptance criteria:**
- [ ] Implement the behaviour described above.
- [ ] Add `@arch-id: SYS-PAY.CNT-LEDGER` to the implementation.
- [ ] Add a test referencing the ID.
- [ ] Replace `D4-T-82ACBEA9` with the tracker ticket ID in `plan_refs` when filed.

## D4-T-84CAAA8A — [SYS-PAY.CNT-API.CMP-WEBHOOK] Implement Webhook Receiver
**Ticket ID:** `D4-T-84CAAA8A`
**Type:** Story
**Status:** planned
**Traceability:** `SYS-PAY.CNT-API.CMP-WEBHOOK`
**Description:** Receives asynchronous PSP callbacks.
**Required annotation:** `@arch-id: SYS-PAY.CNT-API.CMP-WEBHOOK`
**Acceptance criteria:**
- [ ] Implement the behaviour described above.
- [ ] Add `@arch-id: SYS-PAY.CNT-API.CMP-WEBHOOK` to the implementation.
- [ ] Add a test referencing the ID.
- [ ] Replace `D4-T-84CAAA8A` with the tracker ticket ID in `plan_refs` when filed.

## D4-T-7494EF0B — [REL-API-CACHE-01] Implement Read idempotency key
**Ticket ID:** `D4-T-7494EF0B`
**Type:** Integration Task
**Status:** active
**Traceability:** `REL-API-CACHE-01`
**Description:** Read idempotency key from SYS-PAY.CNT-API to SYS-PAY.CNT-CACHE; via Redis / TLS; synchronous
**Required annotation:** `@arch-rel: REL-API-CACHE-01`
**Required test name:** `Test_REL_API_CACHE_01_Behaviour`
**Acceptance criteria:**
- [ ] Implement the behaviour described above.
- [ ] Add `@arch-rel: REL-API-CACHE-01` to the implementation.
- [ ] Add a contract/integration test named `Test_REL_API_CACHE_01_Behaviour`.
- [ ] Replace `D4-T-7494EF0B` with the tracker ticket ID in `plan_refs` when filed.

## D4-T-AA88C648 — [REL-API-EVENTS-01] Implement Publish payment authorized
**Ticket ID:** `D4-T-AA88C648`
**Type:** Integration Task
**Status:** active
**Traceability:** `REL-API-EVENTS-01`
**Description:** Publish payment authorized from SYS-PAY.CNT-API.CMP-ROUTER to SYS-PAY.CNT-EVENTS; via Kafka; asynchronous; classification: restricted: PII
**Required annotation:** `@arch-rel: REL-API-EVENTS-01`
**Required test name:** `Test_REL_API_EVENTS_01_Behaviour`
**Acceptance criteria:**
- [ ] Implement the behaviour described above.
- [ ] Add `@arch-rel: REL-API-EVENTS-01` to the implementation.
- [ ] Add a contract/integration test named `Test_REL_API_EVENTS_01_Behaviour`.
- [ ] Replace `D4-T-AA88C648` with the tracker ticket ID in `plan_refs` when filed.

## D4-T-4FEDB3E3 — [REL-API-LEDGER-01] Implement Record pending authorization
**Ticket ID:** `D4-T-4FEDB3E3`
**Type:** Integration Task
**Status:** active
**Traceability:** `REL-API-LEDGER-01`
**Description:** Record pending authorization from SYS-PAY.CNT-API.CMP-ROUTER to SYS-PAY.CNT-LEDGER; via SQL / TLS 1.3; synchronous; classification: restricted: PII, Financial
**Required annotation:** `@arch-rel: REL-API-LEDGER-01`
**Required test name:** `Test_REL_API_LEDGER_01_Behaviour`
**Acceptance criteria:**
- [ ] Implement the behaviour described above.
- [ ] Add `@arch-rel: REL-API-LEDGER-01` to the implementation.
- [ ] Add a contract/integration test named `Test_REL_API_LEDGER_01_Behaviour`.
- [ ] Replace `D4-T-4FEDB3E3` with the tracker ticket ID in `plan_refs` when filed.

## D4-T-4B008DFE — [REL-API-STRIPE-01] Implement Execute charge
**Ticket ID:** `D4-T-4B008DFE`
**Type:** Integration Task
**Status:** active
**Traceability:** `REL-API-STRIPE-01`
**Description:** Execute charge from SYS-PAY.CNT-API.CMP-ROUTER to EXT-STRIPE; via HTTPS / JSON; synchronous; classification: restricted: PII, Financial; resilience: Circuit Breaker + Exponential Backoff
**Required annotation:** `@arch-rel: REL-API-STRIPE-01`
**Required test name:** `Test_REL_API_STRIPE_01_Behaviour`
**Acceptance criteria:**
- [ ] Implement the behaviour described above.
- [ ] Add `@arch-rel: REL-API-STRIPE-01` to the implementation.
- [ ] Add a contract/integration test named `Test_REL_API_STRIPE_01_Behaviour`.
- [ ] Replace `D4-T-4B008DFE` with the tracker ticket ID in `plan_refs` when filed.

## D4-T-CCAF30CA — [REL-OPERATOR-API-01] Implement Review payment exceptions
**Ticket ID:** `D4-T-CCAF30CA`
**Type:** Integration Task
**Status:** active
**Traceability:** `REL-OPERATOR-API-01`
**Description:** Review payment exceptions from PER-OPERATOR to SYS-PAY.CNT-API; via HTTPS; synchronous
**Required annotation:** `@arch-rel: REL-OPERATOR-API-01`
**Required test name:** `Test_REL_OPERATOR_API_01_Behaviour`
**Acceptance criteria:**
- [ ] Implement the behaviour described above.
- [ ] Add `@arch-rel: REL-OPERATOR-API-01` to the implementation.
- [ ] Add a contract/integration test named `Test_REL_OPERATOR_API_01_Behaviour`.
- [ ] Replace `D4-T-CCAF30CA` with the tracker ticket ID in `plan_refs` when filed.

