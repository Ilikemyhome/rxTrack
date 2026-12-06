
# rxTrack — Defect Reports

**Course:** AD361 — Application Testing  
**Date:** December 5, 2026  
**Branch:** `testing/black-box-defects`

## 1. Defect Register

| ID | Description | Related Test | Severity | Priority | Status |
|---|---|---|---|---|---|
| DEF-001 | Missing prescription search feedback | BB-09 | Minor | Medium | Fix verified; acceptance pending |
| DEF-002 | Remy fails when Remember me is unchecked | BB-13A | Major | High | Targeted fix verified |

Severity and priority are proposed classifications based on observed impact.

## 2. DEF-001 — Missing Prescription Search Feedback

### Defect Information

- **Component:** Patient Dashboard — Prescriptions
- **Type:** Usability
- **Environment:** Local development, macOS, Google Chrome
- **Discovery Technique:** Equivalence Partitioning
- **Precondition:** Authenticated patient with existing prescriptions.

### Steps to Reproduce

1. Log in using a valid patient account.
2. Open the Prescriptions tab.
3. Search for `999999`.

### Expected vs. Actual Result

| Expected | Actual |
|---|---|
| Display zero matching prescriptions and an informative message. | Zero prescriptions displayed without any feedback. |

The missing message may cause users to mistake an empty search result for an application error.

The expected feedback represents a proposed usability requirement.

### Root Cause

**File:** `frontend-react/src/components/PatientDashboard.tsx`

The original implementation filtered prescriptions and rendered matching cards using `.map()` without checking whether the filtered array was empty.

### Original Code

```tsx
{prescriptions
  .filter((rx) =>
    rx.drug_name
      .toLowerCase()
      .includes(searchTerm.toLowerCase()) ||
    rx.rx_number.includes(searchTerm)
  )
  .map((rx) => (
    <PrescriptionCard
      key={rx.id}
      prescription={rx}
    />
  ))}
```

### Corrected Code

```tsx
{(() => {
  const filteredPrescriptions = prescriptions.filter(
    (rx) =>
      rx.drug_name
        .toLowerCase()
        .includes(searchTerm.toLowerCase()) ||
      rx.rx_number.includes(searchTerm)
  );

  return filteredPrescriptions.length === 0 ? (
    <p className="empty-text" role="status">
      {searchTerm
        ? "No prescriptions found. Try a different medication name or Rx number."
        : "No prescriptions available."}
    </p>
  ) : (
    filteredPrescriptions.map((rx) => (
      <PrescriptionCard key={rx.id} prescription={rx} />
    ))
  );
})()}
```

The correction introduces conditional rendering while preserving the original filtering logic. It also reuses the existing CSS class and adds `role="status"` for accessibility support.

### Retesting

| Test ID | Purpose | Result |
|---|---|---|
| CT-01 | Verify empty-state feedback | PASS |
| RT-02 | Verify medication name search | PASS |
| RT-03 | Verify prescription number search | PASS |
| RT-04 | Verify clearing the search | PASS |

### Evidence

| Before Correction | After Correction |
|---|---|
| [BB-09](../evidence/screenshots/BB-09-search-no-results.png) | [CT-01](../evidence/defect-retesting/CT-01-search-no-results-fixed.png) |

**Final Status:** Fix verified through confirmation and regression testing. Team acceptance of the usability requirement remains pending.

## 3. DEF-002 — Remy Chatbot Failure

### Defect Information

- **Component:** Remy AI Assistant
- **Type:** Functional
- **Environment:** Local development, macOS, Google Chrome
- **Endpoint:** `POST /api/chat/`
- **Discovery Technique:** Equivalence Partitioning
- **Reproduction Technique:** Decision Table Testing
- **Precondition:** Valid patient account and configured Gemini API.

### Steps to Reproduce

1. Log in with Remember me unchecked.
2. Open the Chat tab.
3. Submit: `Why is my Mounjaro prescription delayed?`
4. Observe the chatbot and Network panel.

### Expected vs. Actual Result

| Expected | Actual |
|---|---|
| Relevant chatbot response and HTTP 200. | No chatbot response; HTTP 500 Internal Server Error. |

The defect prevents users from accessing Remy under a normal login condition.

### Investigation

The Gemini API key and configured model were tested independently and successfully generated a response. Restarting Django did not resolve the application failure.

The backend returned:

```text
File "api/views_ai.py", line 82, in chat_with_remy
    patient = Patient.objects.get(id=patient_id)

core.models.Patient.DoesNotExist:
Patient matching query does not exist.

POST /api/chat/ HTTP/1.1 500
```

Controlled testing confirmed the difference between both login conditions:

| Remember Me | HTTP Status | Result |
|---|---|---|
| Unchecked | 500 | FAIL |
| Checked | 200 | PASS |

### Root Cause

**Frontend:** `frontend-react/src/components/PatientDashboard.tsx`  
**Backend:** `backend/api/views_ai.py`, original line 82.

The login implementation stores the patient ID in localStorage when Remember me is checked and sessionStorage when it is unchecked.

Remy retrieved the patient ID only from localStorage.

When the identifier was unavailable in localStorage, the backend patient lookup failed. The lookup was outside the existing try block, resulting in an unhandled exception.

### Original Code

```tsx
const patientId = localStorage.getItem("patientId");
```

### Corrected Code

```tsx
const patientId =
  localStorage.getItem("patientId") ||
  sessionStorage.getItem("patientId");
```

The correction retrieves the patient ID from either storage location, consistent with the existing dashboard implementation.

### Retesting

| Test ID | Purpose | Result |
|---|---|---|
| CT-02 | Verify Remy with Remember me unchecked | PASS |
| RT-01 | Verify Remy with Remember me checked | PASS |
| RT-05 | Verify empty-message validation | PASS |
| RT-06 | Verify login, logout, and protected navigation | PASS |

### Evidence

| Before Correction | After Correction |
|---|---|
| [BB-13A — HTTP 500](../evidence/screenshots/BB-13A-remember-me-unchecked.png) | [CT-02 — Successful response](../evidence/defect-retesting/CT-02-remy-session-storage-fixed.png) |

**Final Status:** Targeted frontend fix verified. Backend input validation, exception handling, and patient authorization remain outstanding.

## 4. Additional Technical Findings

| ID | Finding | Recommended Action | Status |
|---|---|---|---|
| TECH-001 | Deprecated `google.generativeai` SDK | Migrate to the supported `google.genai` SDK | Open |
| TECH-002 | Unhandled patient lookup exception | Validate patient identifiers and return controlled error responses | Open |
| TECH-003 | Potential patient authorization weakness | Verify authentication and patient ownership on backend endpoints | Review required |

TECH-003 is a potential security risk identified during source-code review, not a confirmed unauthorized access defect.

## 5. Change Summary

Both targeted frontend corrections were implemented in `PatientDashboard.tsx`.

VS Code automatic formatting introduced additional nonfunctional changes throughout the file.

Confirmation and regression results are documented in [BLACK_BOX_TESTING.md](BLACK_BOX_TESTING.md). Some retesting results rely on tester confirmation and require final screenshot review.

Consolidated testing metrics and remaining risks are documented in [TEST_SUMMARY.md](TEST_SUMMARY.md).
