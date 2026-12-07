
# rxTrack — Black-Box Testing

**Course:** AD361 — Application Testing  
**Date:** December 5, 2026  
**Branch:** `testing/black-box-defects`

## 1. Testing Scope

- Patient registration and authentication.
- Login input validation.
- Prescription search.
- Session management and protected navigation.
- Remy AI assistant.

Testing was performed manually using Chrome DevTools in the local development environment.

For environment details, refer to [TEST_PLAN.md](TEST_PLAN.md).

## 2. Test Design Techniques

### 2.1 Equivalence Partitioning (EP)

| Feature | Partition | Representative Input | Test ID |
|---|---|---|---|
| Registration | Valid patient information | Matching patient record | BB-01 |
| Login | Invalid email format | nova.qa | BB-06 |
| Search | Existing medication name | Mounjaro | BB-07 |
| Search | Existing prescription number | 623890 | BB-08 |
| Search | Nonmatching prescription | 999999 | BB-09 |
| Chatbot | Empty message | Empty string | BB-14 |

### 2.2 Decision Table Testing (DTT)

#### Login Decision Table

| Conditions and Actions | R1 | R2 | R3 | R4 |
|---|---|---|---|---|
| Email provided | Yes | Yes | No | Yes |
| Password provided | Yes | Yes | Yes | No |
| Credentials valid | Yes | No | N/A | N/A |
| Allow login | Yes | No | No | No |
| Display error | No | Yes | Yes | Yes |
| Test ID | BB-02 | BB-03 | BB-04 | BB-05 |

#### Remy Decision Table

| Conditions and Actions | R1 | R2 |
|---|---|---|
| Valid credentials | Yes | Yes |
| Valid chatbot question | Yes | Yes |
| Remember me selected | No | Yes |
| Expected HTTP status | 200 | 200 |
| Actual initial HTTP status | 500 | 200 |
| Test ID | BB-13A | BB-13B |

### 2.3 State Transition Testing (ST)

#### Authentication State Diagram

```mermaid
stateDiagram-v2
    [*] --> LoggedOut
    LoggedOut --> LoggedIn: Valid login
    LoggedOut --> LoggedOut: Invalid login
    LoggedIn --> LoggedOut: Logout
    LoggedOut --> LoggedOut: Attempt dashboard access
```

#### State Transition Table

| Initial State | Action | Expected State | Test ID |
|---|---|---|---|
| Logged out | Valid login | Logged in | BB-02 |
| Logged out | Invalid login | Logged out | BB-03 |
| Logged in | Logout | Logged out | BB-11 |
| Logged out | Access dashboard URL | Logged out | BB-12 |
| All prescriptions | Nonmatching search | No results | BB-09 |
| No results | Clear search | All prescriptions | BB-10 |

## 3. Initial Test Execution

### Test Data

- Account: nova.qa@example.com
- Medication: Mounjaro — Rx 623889
- Medication: Atorvastatin — Rx 623890
- Nonmatching prescription: 999999
- Chatbot question: Why is my Mounjaro prescription delayed?

### Test Results

| ID | Scenario | Technique | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| BB-01 | Valid registration | EP | Account created and linked to patient | Dashboard displays patient and two prescriptions | PASS |
| BB-02 | Valid login | DTT | Dashboard access; HTTP 200 | Dashboard displayed; HTTP 200 | PASS |
| BB-03 | Incorrect password | DTT | Login rejected; HTTP 401 | Invalid credentials message; HTTP 401 | PASS |
| BB-04 | Empty email | DTT | Required-field validation | Email is required; submission prevented | PASS |
| BB-05 | Empty password | DTT | Required-field validation | Tester confirmed validation works | PASS |
| BB-06 | Invalid email format | EP | Invalid email rejected | Browser validation prevents submission | PASS |
| BB-07 | Search medication name | EP | Display Mounjaro only | Correct prescription displayed | PASS |
| BB-08 | Search Rx number | EP | Display Atorvastatin only | Correct prescription displayed | PASS |
| BB-09 | Nonmatching search | EP | No results with informative feedback | Blank results area without feedback | FAIL* |
| BB-10 | Clear search | ST | Restore both prescriptions | Both prescriptions displayed | PASS |
| BB-11 | Logout | ST | Return to login screen | Login screen displayed | PASS |
| BB-12 | Dashboard access after logout | ST | Deny dashboard access | Redirected to login | PASS |
| BB-13A | Remy — Remember me unchecked | DTT | Relevant response; HTTP 200 | No response; HTTP 500 | FAIL |
| BB-13B | Remy — Remember me checked | DTT | Relevant response; HTTP 200 | Relevant response; HTTP 200 | PASS |
| BB-14 | Empty chatbot message | EP | Prevent submission | No empty message or request observed | PASS |

\* BB-09 failed a proposed usability criterion. Functional filtering worked correctly.

BB-13 was expanded into two test conditions during defect investigation.

### Evidence

| Test ID | Screenshot |
|---|---|
| BB-01 | [Evidence](../evidence/screenshots/BB-01-successful-registration.png) |
| BB-02 | [Evidence](../evidence/screenshots/BB-02-successful-login.png) |
| BB-03 | [Evidence](../evidence/screenshots/BB-03-incorrect-password.png) |
| BB-04 | [Evidence](../evidence/screenshots/BB-04-empty-email.png) |
| BB-05 | [Evidence](../evidence/screenshots/BB-05-empty-password.png) |
| BB-06 | [Evidence](../evidence/screenshots/BB-06-invalid-email.png) |
| BB-07 | [Evidence](../evidence/screenshots/BB-07-search-by-medication-name.png) |
| BB-08 | [Evidence](../evidence/screenshots/BB-08-search-by-rx-number.png) |
| BB-09 | [Evidence](../evidence/screenshots/BB-09-search-no-results.png) |
| BB-10 | [Evidence](../evidence/screenshots/BB-10-clear-search.png) |
| BB-11 | [Evidence](../evidence/screenshots/BB-11-successful-logout.png) |
| BB-12 | [Evidence](../evidence/screenshots/BB-12-unauthorized-dashboard-access.png) |
| BB-13A | [Evidence](../evidence/screenshots/BB-13A-remember-me-unchecked.png) |
| BB-13B | [Evidence](../evidence/screenshots/BB-13B-remember-me-checked.png) |
| BB-14 | [Evidence](../evidence/screenshots/BB-14-empty-ai-question.png) |

## 4. Defect Traceability

| Defect ID | Description | Failed Test | Confirmation Test |
|---|---|---|---|
| DEF-001 | Missing search feedback | BB-09 | CT-01 |
| DEF-002 | Remy fails without Remember me | BB-13A | CT-02 |

See [DEFECT_REPORTS.md](DEFECT_REPORTS.md) for reproduction steps, root causes, and corrections.

## 5. Confirmation Testing

| ID | Defect | Test Input | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| CT-01 | DEF-001 | Search 9999 | Display empty-state message | Informative message displayed | PASS |
| CT-02 | DEF-002 | Remember me unchecked; valid question | Remy generates response | Successful response confirmed by tester | PASS |

CT-01 used a different value from BB-09 within the same nonmatching equivalence partition. CT-02's exact HTTP status requires screenshot verification.

### Evidence

- [CT-01 — Search feedback corrected](../evidence/defect-retesting/CT-01-search-no-results-fixed.png)
- [CT-02 — Remy corrected](../evidence/defect-retesting/CT-02-remy-session-storage-fixed.png)

## 6. Regression Testing

| ID | Scenario | Expected Result | Actual Result | Status | Evidence |
|---|---|---|---|---|---|
| RT-01 | Remy with Remember me checked | Successful response | Chatbot works | PASS | [Screenshot](../evidence/defect-retesting/RT-01-remy-local-storage.png) |
| RT-02 | Search medication name | Display Mounjaro only | Correct result displayed | PASS | [Screenshot](../evidence/defect-retesting/RT-02-search-by-medication-name.png) |
| RT-03 | Search Rx number | Display Atorvastatin only | Correct result displayed | PASS | [Screenshot](../evidence/defect-retesting/RT-03-search-by-rx-number.png) |
| RT-04 | Clear search | Restore both prescriptions | Both prescriptions restored | PASS | [Screenshot](../evidence/defect-retesting/RT-04-clear-search.png) |
| RT-05 | Empty chatbot message | Prevent submission | Validation works | PASS | [Screenshot](../evidence/defect-retesting/RT-05-empty-ai-question.png) |
| RT-06 | Login, logout, and protected navigation | Correct authentication transitions | Expected behavior confirmed | PASS | [Screenshot](../evidence/defect-retesting/RT-06-login-logout.png) |

Regression results were confirmed by the tester. Screenshot filenames were verified through directory listings; their contents require final review.

Authentication tests establish frontend behavior only, not backend authorization or server-side token invalidation.

For consolidated metrics, outstanding risks, and the final quality assessment, refer to [TEST_SUMMARY.md](TEST_SUMMARY.md).
