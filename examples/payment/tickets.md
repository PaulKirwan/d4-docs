# D4 Work Breakdown

## [SYS-PAY.CNT-API] Implement Payment Gateway API
**Type:** Epic
**Status:** active
**Traceability:** `SYS-PAY.CNT-API`
**Standards:** PCI-DSS v4.0
**Required annotation:** `@arch-id: SYS-PAY.CNT-API`
**Acceptance criteria:**
- [ ] Implement the behaviour described above.
- [ ] Add `@arch-id: SYS-PAY.CNT-API` to the implementation.
- [ ] Add a test referencing the ID.

## [SYS-PAY.CNT-CACHE] Implement Payment Cache
**Type:** Epic
**Status:** active
**Traceability:** `SYS-PAY.CNT-CACHE`
**Required annotation:** `@arch-id: SYS-PAY.CNT-CACHE`
**Acceptance criteria:**
- [ ] Implement the behaviour described above.
- [ ] Add `@arch-id: SYS-PAY.CNT-CACHE` to the implementation.
- [ ] Add a test referencing the ID.

## [SYS-PAY.CNT-EVENTS] Implement Payment Event Bus
**Type:** Epic
**Status:** active
**Traceability:** `SYS-PAY.CNT-EVENTS`
**Required annotation:** `@arch-id: SYS-PAY.CNT-EVENTS`
**Acceptance criteria:**
- [ ] Implement the behaviour described above.
- [ ] Add `@arch-id: SYS-PAY.CNT-EVENTS` to the implementation.
- [ ] Add a test referencing the ID.

## [SYS-PAY.CNT-LEDGER] Implement Double-Entry Ledger
**Type:** Epic
**Status:** active
**Traceability:** `SYS-PAY.CNT-LEDGER`
**Standards:** ACID, SOC2
**Required annotation:** `@arch-id: SYS-PAY.CNT-LEDGER`
**Acceptance criteria:**
- [ ] Implement the behaviour described above.
- [ ] Add `@arch-id: SYS-PAY.CNT-LEDGER` to the implementation.
- [ ] Add a test referencing the ID.

## [SYS-PAY.CNT-API.CMP-WEBHOOK] Implement Webhook Receiver
**Type:** Story
**Status:** planned
**Traceability:** `SYS-PAY.CNT-API.CMP-WEBHOOK`
**Description:** Receives asynchronous PSP callbacks.
**Required annotation:** `@arch-id: SYS-PAY.CNT-API.CMP-WEBHOOK`
**Acceptance criteria:**
- [ ] Implement the behaviour described above.
- [ ] Add `@arch-id: SYS-PAY.CNT-API.CMP-WEBHOOK` to the implementation.
- [ ] Add a test referencing the ID.

## [REL-API-CACHE-01] Implement Read idempotency key
**Type:** Integration Task
**Status:** active
**Traceability:** `REL-API-CACHE-01`
**Required annotation:** `@arch-rel: REL-API-CACHE-01`
**Required test name:** `Test_REL_API_CACHE_01_Behaviour`
**Acceptance criteria:**
- [ ] Implement the behaviour described above.
- [ ] Add `@arch-rel: REL-API-CACHE-01` to the implementation.
- [ ] Add a contract/integration test named `Test_REL_API_CACHE_01_Behaviour`.

## [REL-API-EVENTS-01] Implement Publish payment authorized
**Type:** Integration Task
**Status:** active
**Traceability:** `REL-API-EVENTS-01`
**Required annotation:** `@arch-rel: REL-API-EVENTS-01`
**Required test name:** `Test_REL_API_EVENTS_01_Behaviour`
**Acceptance criteria:**
- [ ] Implement the behaviour described above.
- [ ] Add `@arch-rel: REL-API-EVENTS-01` to the implementation.
- [ ] Add a contract/integration test named `Test_REL_API_EVENTS_01_Behaviour`.

## [REL-API-LEDGER-01] Implement Record pending authorization
**Type:** Integration Task
**Status:** active
**Traceability:** `REL-API-LEDGER-01`
**Required annotation:** `@arch-rel: REL-API-LEDGER-01`
**Required test name:** `Test_REL_API_LEDGER_01_Behaviour`
**Acceptance criteria:**
- [ ] Implement the behaviour described above.
- [ ] Add `@arch-rel: REL-API-LEDGER-01` to the implementation.
- [ ] Add a contract/integration test named `Test_REL_API_LEDGER_01_Behaviour`.

## [REL-API-STRIPE-01] Implement Execute charge
**Type:** Integration Task
**Status:** active
**Traceability:** `REL-API-STRIPE-01`
**Required annotation:** `@arch-rel: REL-API-STRIPE-01`
**Required test name:** `Test_REL_API_STRIPE_01_Behaviour`
**Acceptance criteria:**
- [ ] Implement the behaviour described above.
- [ ] Add `@arch-rel: REL-API-STRIPE-01` to the implementation.
- [ ] Add a contract/integration test named `Test_REL_API_STRIPE_01_Behaviour`.

## [REL-OPERATOR-API-01] Implement Review payment exceptions
**Type:** Integration Task
**Status:** active
**Traceability:** `REL-OPERATOR-API-01`
**Required annotation:** `@arch-rel: REL-OPERATOR-API-01`
**Required test name:** `Test_REL_OPERATOR_API_01_Behaviour`
**Acceptance criteria:**
- [ ] Implement the behaviour described above.
- [ ] Add `@arch-rel: REL-OPERATOR-API-01` to the implementation.
- [ ] Add a contract/integration test named `Test_REL_OPERATOR_API_01_Behaviour`.

