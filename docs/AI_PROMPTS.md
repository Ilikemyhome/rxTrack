# rxTrack — AI-Assisted Testing

**Course:** AD361 — Application Testing  
**Date:** December 5, 2026  
**AI Tool:** ChatGPT  
**Branch:** `testing/black-box-defects`

The prompts documented below are structured refinements of the original AI-assisted testing interactions. The findings, corrections, and verification results reflect the work performed during the project.

## 1. AI-01 — Root Cause Analysis

**Testing Activity:** Defect investigation and debugging  
**Related Defect:** DEF-002  
**Related Test Cases:** BB-13A, BB-13B

### Context

During black-box testing, Remy returned HTTP 500 when Remember me was unchecked but worked when it was selected.

Independent Gemini API testing confirmed that the API key and configured model were operational. Django logs identified a `Patient.DoesNotExist` exception.

Relevant source files:

- `frontend-react/src/components/Login.tsx`
- `frontend-react/src/components/PatientDashboard.tsx`
- `backend/api/views_ai.py`

### Refined Prompt

> Act as a senior software test engineer performing root cause analysis on a functional defect in rxTrack.
>
> During black-box testing, the Remy AI chatbot returned HTTP 500 when the user logged in with Remember me unchecked. However, the same account and chatbot question returned HTTP 200 when Remember me was selected.
>
> Independent testing confirmed that the Gemini API key and configured model successfully generate responses. The Django traceback reports a Patient.DoesNotExist exception in chat_with_remy during the patient lookup.
>
> Analyze the provided frontend and backend source code to identify the underlying cause. Examine how authentication information and patient identifiers are stored, retrieved, and transmitted between React and Django.
>
> Distinguish confirmed findings from hypotheses. Recommend the smallest necessary code correction, identify related error-handling and authorization risks, and propose confirmation and regression tests.
>
> Avoid hardcoding patient identifiers or introducing unrelated architectural changes.

### Response Evaluation

The AI-assisted investigation identified the following findings:

- Login stores the patient ID in either localStorage or sessionStorage.
- The chatbot retrieves the patient ID only from localStorage.
- The backend patient lookup occurs outside the existing try block.
- Missing or invalid patient identifiers can produce an unhandled exception.

The initial hypothesis that Gemini configuration caused the failure was rejected after independent API testing.

The recommended frontend correction was:

```tsx
const patientId =
  localStorage.getItem("patientId") || sessionStorage.getItem("patientId");
```

This correction makes patient ID retrieval consistent with the existing dashboard implementation without introducing unrelated changes.

### Verification

The source-code findings were manually reviewed. The correction was implemented and evaluated through confirmation and regression testing.

| Verification                   | Result |
| ------------------------------ | ------ |
| Independent Gemini API request | PASS   |
| CT-02 — Remember me unchecked  | PASS   |
| RT-01 — Remember me checked    | PASS   |
| RT-05 — Empty chatbot message  | PASS   |

### Decision and Outcome

**Accepted with limitations.**

AI assistance helped eliminate an incorrect hypothesis, identify the underlying cause, and implement a targeted frontend correction.

The correction was verified through application execution. Backend input validation, exception handling, and patient authorization recommendations remain outstanding.

**Evidence:** [DEF-002](DEFECT_REPORTS.md)

---

## 2. AI-02 — Static Code Review

**Testing Activity:** AI-assisted static testing  
**Related Defect:** DEF-001  
**Target File:** `frontend-react/src/components/PatientDashboard.tsx`

### Context

The prescription search feature returned an empty interface when no prescriptions matched the search input.

The source code was reviewed to identify the cause and evaluate the proposed correction without relying exclusively on application execution.

### Refined Prompt

> Perform a manual static code review of the attached PatientDashboard.tsx file for rxTrack without executing the application.
>
> Evaluate the implementation for potential functional defects, inconsistent state management, missing input validation, improper exception handling, accessibility issues, and insecure handling of patient identifiers.
>
> Pay particular attention to prescription filtering, conditional rendering, empty-state handling, chatbot request construction, browser storage retrieval, and HTTP response handling.
>
> Present each finding in a table containing a finding ID, source-code location, description, potential impact, severity, recommended correction, and verification method.
>
> Distinguish confirmed code-level defects from potential runtime risks that require dynamic testing. Do not classify formatting preferences as functional defects, and do not modify unrelated application features.

### Response Evaluation

The AI-assisted review and subsequent source-code investigation identified the following findings:

| Finding                                   | Source Location                                 | Evaluation                                                    |
| ----------------------------------------- | ----------------------------------------------- | ------------------------------------------------------------- |
| Missing empty-state rendering             | Prescription filtering                          | Verified through BB-09 against a proposed usability criterion |
| Inconsistent patient ID retrieval         | handleSend                                      | Verified through BB-13A and BB-13B                            |
| Missing closing JSX elements              | Prescriptions section during initial correction | Verified and corrected                                        |
| Missing explicit HTTP response validation | handleSend                                      | Requires further improvement                                  |
| Potential patient authorization weakness  | Chatbot request construction                    | Requires backend verification                                 |

The recommended prescription search correction introduced conditional rendering based on the number of matching prescriptions.

The existing filtering logic was preserved. An informative message and `role="status"` were added.

During implementation, AI-assisted review also identified missing closing JSX elements introduced during the initial correction. These elements were restored before confirmation testing.

Automatic formatting changes were not classified as functional defects.

### Verification

The proposed correction was reviewed against the original implementation using Git diff.

| Verification                                  | Result |
| --------------------------------------------- | ------ |
| CT-01 — Search with no matching prescriptions | PASS   |
| RT-02 — Search by medication name             | PASS   |
| RT-03 — Search by prescription number         | PASS   |
| RT-04 — Clear search                          | PASS   |

### Decision and Outcome

**Accepted with limitations.**

The relevant recommendations were implemented and verified through manual source-code inspection, Git diff review, confirmation testing, and regression testing.

Additional error-handling and potential authorization concerns were documented for future investigation rather than introducing unrelated changes.

**Evidence:** [DEF-001](DEFECT_REPORTS.md)

---

## 3. AI-03 — Risk-Based Regression Test Selection

**Testing Activity:** Confirmation and regression test design  
**Related Defects:** DEF-001, DEF-002

### Context

Two frontend corrections were implemented in `PatientDashboard.tsx`:

1. Conditional rendering for prescription searches with no matching results.
2. Patient ID retrieval from both localStorage and sessionStorage.

A focused regression suite was needed to evaluate potentially affected functionality.

### Refined Prompt

> Act as a quality assurance engineer preparing a risk-based regression test suite for rxTrack following two defect corrections.
>
> The first correction introduces conditional rendering to display an informative empty-state message when prescription searches return no matching results.
>
> The second correction changes the Remy chatbot's patient ID retrieval to support both localStorage and sessionStorage.
>
> Analyze the potential impact of these changes on existing prescription search, authentication, session management, navigation, and chatbot functionality.
>
> Design a focused set of confirmation and regression tests. Clearly distinguish between tests that verify the original defects are corrected and tests that verify previously working functionality remains operational.
>
> For each test, provide a unique ID, related defect, affected functionality, preconditions, test input, expected result, and priority.
>
> Minimize redundant test cases while maintaining adequate coverage of the affected workflows. Do not report any test as passed until execution evidence is provided.

### Response Evaluation

The AI-assisted testing process identified the following affected workflows:

- Prescription filtering and empty-state rendering.
- Chatbot patient context retrieval.
- Browser session storage.
- Authentication and protected navigation.
- Empty-message validation.

Two confirmation tests were selected to verify the targeted defect corrections.

Six regression tests were selected to evaluate previously working functionality that could potentially be affected by the changes.

### Verification

| Test ID | Test Type    | Scenario                                 | Result |
| ------- | ------------ | ---------------------------------------- | ------ |
| CT-01   | Confirmation | Prescription search empty-state feedback | PASS   |
| CT-02   | Confirmation | Remy with Remember me unchecked          | PASS   |
| RT-01   | Regression   | Remy with Remember me checked            | PASS   |
| RT-02   | Regression   | Search by medication name                | PASS   |
| RT-03   | Regression   | Search by prescription number            | PASS   |
| RT-04   | Regression   | Clear prescription search                | PASS   |
| RT-05   | Regression   | Empty chatbot message                    | PASS   |
| RT-06   | Regression   | Login, logout, and protected navigation  | PASS   |

All eight tests were manually executed. Results were recorded based on observed application behavior and tester confirmation.

### Decision and Outcome

**Accepted.**

The recommended testing approach was implemented successfully. The selected tests evaluated both targeted corrections and their impact on existing functionality.

No regressions were reported within the tested scope. Comprehensive backend security testing remains outside the completed regression suite.

**Evidence:** [BLACK_BOX_TESTING.md](BLACK_BOX_TESTING.md)

---

## 4. AI Usage Summary

| Activity                          | Decision                  | Verification Method                                                          |
| --------------------------------- | ------------------------- | ---------------------------------------------------------------------------- |
| AI-01 — Root cause analysis       | Accepted with limitations | API diagnostics, terminal logs, source-code inspection, confirmation testing |
| AI-02 — Static code review        | Accepted with limitations | Manual inspection, Git diff, confirmation and regression testing             |
| AI-03 — Regression test selection | Accepted                  | Manual test execution and screenshot evidence                                |

AI assistance supported defect investigation, source-code review, and risk-based test selection throughout the testing process.

Recommendations were independently evaluated using source-code inspection, application execution, terminal output, and testing evidence.

The initial Gemini configuration hypothesis was rejected after verification. Relevant frontend recommendations were accepted and implemented, while additional technical concerns were documented for future investigation.

The documented professional prompts are refined representations of the original AI interactions and were not separately executed verbatim. The original conversation contains the actual interaction history.

AI-generated recommendations were not treated as verified findings without supporting evidence.

API keys, passwords, authentication tokens, and sensitive patient information are excluded from this public documentation.
