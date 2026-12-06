
# rxTrack — Test Plan

**Course:** AD361 — Application Testing  
**Application:** rxTrack  
**Version:** 1.0  
**Repository:** https://github.com/Ilikemyhome/rxTrack

## 1. Application Overview

rxTrack is a patient-facing prescription management application that allows users to access prescription information, monitor medication status, receive notifications, and interact with Remy, an AI-powered assistant that explains prescription and insurance information.

### Technology Stack

| Component | Technology |
|---|---|
| Frontend | React, TypeScript |
| Backend | Django, Django REST Framework |
| Database | PostgreSQL |
| AI Integration | Google Gemini API |
| Version Control | Git, GitHub |

## 2. Test Objectives

- Verify the functionality of critical patient workflows.
- Evaluate input validation and authentication behavior.
- Identify functional, usability, and source-code defects.
- Evaluate statement and branch coverage through automated testing.
- Implement and verify defect corrections.
- Assess the impact of corrections through regression testing.
- Evaluate AI-assisted testing recommendations through independent verification.

## 3. Testing Scope

### In Scope

| Feature | Testing Focus |
|---|---|
| Patient registration | Valid registration, patient matching, duplicate accounts |
| Authentication | Valid and invalid credentials, required fields |
| Session management | Remember me, logout, protected navigation |
| Prescription search | Medication name, Rx number, empty results |
| Remy AI assistant | Valid questions, empty input, session-dependent behavior |
| Prescription AI explanations | Automated testing with mocked AI responses |
| Source code | Static review, automated analysis, maintainability |
| Defect corrections | Confirmation and regression testing |

### Out of Scope

- Production deployment testing.
- Load, stress, and scalability testing.
- Comprehensive penetration testing.
- Cross-browser and mobile compatibility testing.
- Clinical accuracy of AI-generated medical information.
- Integration with external pharmacy systems.
- Complete testing of all prescription management features.

## 4. Roles and Responsibilities

| Role | Responsibilities |
|---|---|
| Tester 1 | Black-box test design, manual execution, defect reporting, frontend corrections, confirmation and regression testing |
| Tester 2 | Static testing, white-box test development, automated execution, coverage analysis |
| Both Team Members | Test planning, AI-assisted testing, peer review, documentation, GitHub collaboration, final presentation |

Individual contributions are documented in [PARTNER_CONTRIBUTIONS.md](PARTNER_CONTRIBUTIONS.md).

## 5. Test Approach

### 5.1 Test Levels

| Level | Application |
|---|---|
| Component Testing | Individual backend functions and application logic |
| Integration Testing | Frontend-backend communication, database operations, AI integration |
| System Testing | Complete user-facing workflows |

### 5.2 Test Types

| Type | Purpose |
|---|---|
| Functional Testing | Verify expected application behavior |
| Usability Testing | Evaluate user feedback and interface behavior |
| Static Testing | Identify defects without executing the application |
| Confirmation Testing | Verify defect corrections |
| Regression Testing | Detect unintended effects of code changes |

### 5.3 Test Techniques

| Technique | Approach |
|---|---|
| Equivalence Partitioning | Test representative valid and invalid input groups |
| Decision Table Testing | Evaluate combinations of authentication and session conditions |
| State Transition Testing | Evaluate login, logout, navigation, and search transitions |
| Statement Testing | Evaluate executable source-code coverage |
| Branch Testing | Evaluate alternative decision outcomes |
| Loop Testing | Evaluate iteration behavior where applicable |

Statement, branch, and loop testing results must be supported by automated execution evidence. Statement coverage alone does not establish branch or loop coverage.

### 5.4 Manual and Automated Testing

| Approach | Activities |
|---|---|
| Manual | User workflows, input validation, usability, confirmation, regression |
| Automated | Backend tests, API behavior, mocked AI responses, coverage analysis |
| Static | Manual source-code review and automated static analysis |
| AI-Assisted | Root cause analysis, source-code review, regression test selection |

AI-generated recommendations must be reviewed and verified before acceptance.

## 6. Test Environment

| Component | Configuration |
|---|---|
| Operating System | macOS |
| Browser | Google Chrome |
| Frontend | http://localhost:3001 |
| Backend | http://127.0.0.1:8000 |
| Database | Local PostgreSQL |
| IDE | Visual Studio Code |
| Manual Testing Tools | Chrome DevTools, Terminal |
| Automated Testing Framework | Django TestCase, DRF APIClient |
| Mocking | Python unittest.mock |
| Coverage Tool | coverage.py |
| Static Analysis | Manual review and automated analysis tool |
| AI Assistance | ChatGPT |
| Version Control | Git and GitHub |

The automated static analysis tool and its execution results must be documented separately.

### Test Data

Testing uses demonstration patient records, dedicated test accounts, existing prescription records, valid and invalid credentials, and representative chatbot questions.

Passwords, API keys, authentication tokens, and sensitive patient information must not be committed to the public repository.

## 7. Risk Register

### Product Risks

| ID | Risk | Likelihood | Impact | Risk Level | Mitigation |
|---|---|---|---|---|---|
| PR-01 | Unauthorized access to patient information | Medium | High | High | Review authentication and authorization; test protected resources |
| PR-02 | Chatbot failure under valid login conditions | Medium | High | High | Test both Remember me conditions and inspect API responses |
| PR-03 | Incorrect prescription search results | Medium | High | High | Test medication names, Rx numbers, and nonmatching inputs |
| PR-04 | Missing input validation | Medium | Medium | Medium | Test invalid, empty, and unexpected inputs |
| PR-05 | Unhandled backend exceptions | Medium | High | High | Inspect error logs and test negative scenarios |
| PR-06 | Inadequate interface feedback | Medium | Medium | Medium | Verify validation messages and empty states |
| PR-07 | Inaccurate AI-generated explanations | Medium | High | High | Use controlled test questions and identify limitations |
| PR-08 | AI service or dependency failure | Medium | Medium | Medium | Verify API configuration and review dependency warnings |

### Project Risks

| ID | Risk | Likelihood | Impact | Risk Level | Mitigation |
|---|---|---|---|---|---|
| PJ-01 | Limited testing time | High | Medium | High | Prioritize critical workflows |
| PJ-02 | Environment configuration problems | Medium | High | High | Verify local services and dependencies before testing |
| PJ-03 | Merge conflicts between team branches | Medium | Medium | Medium | Use separate branches and pull requests |
| PJ-04 | Insufficient test evidence | Medium | Medium | Medium | Record results, screenshots, and coverage reports |
| PJ-05 | Incorrect AI recommendations | Medium | Medium | Medium | Independently review and verify AI output |

Risk ratings represent qualitative planning estimates.

## 8. Entry Criteria

Testing may begin when:

- The shared repository is accessible to both team members.
- The frontend, backend, and database are operational.
- Valid demonstration patient accounts and prescription records are available.
- Test objectives, scope, and responsibilities are defined.
- Required testing tools are installed.
- Gemini API configuration is operational for live chatbot testing.

## 9. Exit Criteria

Testing may be considered complete for the project scope when:

- At least six black-box test cases have been executed using at least two testing techniques.
- At least four automated white-box test cases have been implemented and executed.
- Statement and branch coverage results are documented, with loop testing addressed where applicable.
- At least one source-code file has undergone manual static review.
- Automated static analysis has been executed and its findings documented.
- At least two defect reports include reproduction steps, corrections, and retesting results.
- All selected confirmation and regression tests pass, or remaining failures are documented.
- At least three focused AI-assisted testing activities include actual prompts, response evaluations, and verification.
- Outstanding risks and unresolved defects are documented.
- Both team members have contributed through GitHub commits and pull requests.
- Required documentation, evidence, and presentation materials are available.

Achievement of these criteria is evaluated in [TEST_SUMMARY.md](TEST_SUMMARY.md).

## 10. Test Schedule

| Phase | Activity | Responsible |
|---|---|---|
| 1 | Application review and test planning | Both |
| 2 | Manual and automated static testing | Tester 2 |
| 3 | Black-box test design and execution | Tester 1 |
| 4 | White-box test development and execution | Tester 2 |
| 5 | Defect investigation and correction | Both |
| 6 | Confirmation and regression testing | Tester 1 |
| 7 | Results consolidation and peer review | Both |
| 8 | Repository submission and presentation | Both |

## 11. Communication and Defect Management

| Information | Method | Frequency |
|---|---|---|
| Testing progress | Team communication | During testing |
| Identified defects | Defect reports and GitHub | Upon discovery |
| Source-code corrections | Git commits and pull requests | After implementation |
| Testing results | Shared documentation | After execution |
| Final quality assessment | Test summary and presentation | Before submission |

Defects are tracked using unique identifiers and linked to the corresponding test cases, source-code corrections, and retesting evidence.

## 12. Deliverables

| Deliverable | Location |
|---|---|
| Test Plan | `docs/TEST_PLAN.md` |
| Black-Box Testing | `docs/BLACK_BOX_TESTING.md` |
| Static Testing | `docs/STATIC_TESTING.md` |
| White-Box Testing | `docs/WHITE_BOX_TESTING.md` |
| Defect Reports | `docs/DEFECT_REPORTS.md` |
| AI-Assisted Testing | `docs/AI_PROMPTS.md` |
| Test Summary | `docs/TEST_SUMMARY.md` |
| Partner Contributions | `docs/PARTNER_CONTRIBUTIONS.md` |
| Automated Test Cases | `backend/core/tests.py` |
| Code Coverage Report | Backend coverage report |
| Initial Testing Evidence | `evidence/screenshots/` |
| Retesting Evidence | `evidence/defect-retesting/` |
| Final Presentation | Shared repository |

Deliverable locations are planned repository destinations. Partner testing artifacts and final presentation materials require verification before submission.
