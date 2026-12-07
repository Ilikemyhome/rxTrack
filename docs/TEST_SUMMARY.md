
# rxTrack — Test Summary Report

**Course:** AD361 — Application Testing  
**Date:** December 5, 2026  
**Repository:** [rxTrack](https://github.com/Ilikemyhome/rxTrack)

## 1. Testing Results

### Black-Box Testing

| Testing Phase | Executed | Passed | Failed | Pass Rate |
|---|---:|---:|---:|---:|
| Initial black-box testing | 15 | 13 | 2 | 86.7% |
| Confirmation testing | 2 | 2 | 0 | 100% |
| Regression testing | 6 | 6 | 0 | 100% |
| **Total** | **23** | **21** | **2** | **91.3%** |

The two original failures were retained in the historical testing record. All eight selected post-correction tests passed based on observed behavior and tester confirmation.

**Testing techniques applied:**

- Equivalence Partitioning
- Decision Table Testing
- State Transition Testing

Detailed results: [BLACK_BOX_TESTING.md](BLACK_BOX_TESTING.md)

### White-Box Testing

The partner's automated test suite contains six test cases covering:

- Successful authentication.
- Unsuccessful authentication.
- Duplicate email registration.
- Registration with a matching patient record.
- Registration without a matching patient record.
- AI-generated prescription explanations using mocked responses.

The suite uses Django TestCase, DRF APIClient, and Python unittest.mock.

Final automated execution results require partner verification.

### Code Coverage

The existing partner coverage report contains the following results:

| Metric | Reported Result |
|---|---:|
| Executable statements | 517 |
| Executed statements | 353 |
| Missed statements | 164 |
| Overall statement coverage | 68% |
| Branch coverage | Not reported |
| Loop coverage | Not verified |

#### Coverage by Selected Module

| Module | Statement Coverage |
|---|---:|
| api/views.py | 50% |
| api/views_ai.py | 54% |
| core/models.py | 90% |
| core/serializers.py | 45% |
| core/views.py | 63% |
| core/tests.py | 100% |
| insurance_codes/interpreter.py | 16% |

The reported coverage includes test files and was obtained from the partner's testing branch. Coverage has not been independently reproduced on the combined application version.

Additional branch coverage and applicable loop testing require verification.

### Static Testing

Manual source-code review identified functional, usability, reliability, and potential security concerns in the patient dashboard and AI request handling.

The reviewed frontend corrections are documented in [DEFECT_REPORTS.md](DEFECT_REPORTS.md).

The partner's automated static analysis results require verification.

## 2. Defect Summary

| ID | Description | Severity | Priority | Status |
|---|---|---|---|---|
| DEF-001 | Missing prescription search feedback | Minor | Medium | Fix verified; acceptance pending |
| DEF-002 | Remy fails when Remember me is unchecked | Major | High | Targeted frontend fix verified |

| Metric | Result |
|---|---:|
| Defect findings | 2 |
| Targeted corrections implemented | 2 |
| Targeted corrections verified | 2 |
| Post-correction test failures | 0 |

Detailed defect reports: [DEFECT_REPORTS.md](DEFECT_REPORTS.md)

## 3. AI-Assisted Testing

| Activity | Purpose | Outcome |
|---|---|---|
| Root cause analysis | Investigate chatbot failure | Frontend storage inconsistency identified and corrected |
| Static code review | Evaluate source-code defects | Conditional rendering and JSX corrections verified |
| Regression test selection | Evaluate the impact of corrections | Eight post-correction tests completed |

AI recommendations were evaluated through source-code inspection, terminal diagnostics, and manual testing.

The professional follow-up prompts require final execution and response documentation.

See [AI_PROMPTS.md](AI_PROMPTS.md).

## 4. Exit Criteria Evaluation

| Exit Criterion | Status |
|---|---|
| Minimum six black-box test cases | Met |
| Minimum two black-box testing techniques | Met |
| Minimum four automated white-box test cases implemented | Met |
| Automated test execution results documented | Pending verification |
| Statement coverage documented | Met — partner report |
| Branch coverage documented | Pending |
| Loop testing addressed where applicable | Pending |
| Manual source-code review | Met |
| Automated static analysis documented | Pending verification |
| Minimum two defect reports | Met |
| Defect corrections and confirmation testing | Met |
| Regression testing completed | Met |
| Three focused AI activities with complete prompt records | Partially met |
| Outstanding risks documented | Met |
| Both partners' commits and pull requests verified | Pending verification |
| Final documentation and presentation | In progress |

The completed black-box testing scope meets its planned functional testing objectives. Overall project completion remains dependent on the outstanding deliverables.

## 5. Outstanding Risks and Findings

| ID | Risk or Finding | Recommended Action |
|---|---|---|
| TECH-001 | Deprecated Gemini Python SDK | Migrate to the supported SDK |
| TECH-002 | Unhandled patient lookup exception | Implement backend validation and exception handling |
| TECH-003 | Potential patient authorization weakness | Verify authentication and patient ownership |
| RISK-004 | Limited statement coverage | Expand automated test coverage |
| RISK-005 | Unverified branch and loop coverage | Execute additional white-box tests |
| RISK-006 | Untested empty prescription dataset | Verify behavior for patients without prescriptions |
| RISK-007 | Limited AI response validation | Expand AI integration and response accuracy testing |

TECH-003 represents a potential security concern, not a confirmed unauthorized access defect.

## 6. Testing Limitations

- Testing was conducted in a local development environment using Google Chrome.
- Manual testing primarily used one demonstration patient account.
- Frontend route protection was tested, but backend authorization was not fully verified.
- Automated coverage results have not been independently reproduced.
- Some confirmation and regression results require final screenshot review.
- Performance, mobile compatibility, comprehensive security testing, and clinical accuracy were outside the completed testing scope.

## 7. Final Quality Assessment

The tested rxTrack workflows demonstrated improved functional reliability and usability following the two frontend corrections.

Initial black-box testing achieved an 86.7% pass rate. All eight selected confirmation and regression tests passed after the corrections.

The existing automated coverage report indicates 68% statement coverage, suggesting that additional automated testing is necessary.

