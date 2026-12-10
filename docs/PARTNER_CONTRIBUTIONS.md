# rxTrack — Partner Contributions

**Course:** AD361 — Application Testing  
**Repository:** [rxTrack](https://github.com/Ilikemyhome/rxTrack)

## 1. Team Members

| Team Member      | GitHub Username | Primary Responsibility                              |
| ---------------- | --------------- | --------------------------------------------------- |
| Victoria Salomon | PaulinaS123     | Black-box testing and defect management             |
| Ingrid Arenas    | Ilikemyhome     | Project Owner; Static testing and white-box testing |

## 2. Individual Contributions

### Victoria Salomon

- Defined test objectives, scope, testing strategy, risks, and completion criteria.
- Designed black-box test cases using Equivalence Partitioning, Decision Table Testing, and State Transition Testing.
- Executed 15 initial black-box tests covering registration, authentication, prescription search, session management, and the Remy AI assistant.
- Identified and documented two defect findings.
- Conducted root cause analysis using Chrome DevTools, terminal logs, and source-code inspection.
- Performed manual static review of `PatientDashboard.tsx`.
- Implemented two frontend defect corrections.
- Executed two confirmation tests and six regression tests.
- Used AI assistance for defect investigation, source-code review, and regression test selection.
- Collected and organized testing evidence.
- Prepared testing documentation and consolidated results.

### Ingrid Arenas

- Configured and maintained the rxTrack test environment and repository.
- Performed manual static testing of api/views.py.
- Conducted automated static analysis using Flake8 and corrected identified code quality issues.
- Created and executed automated white-box tests for authentication, signup validation, patient matching, and AI prescription explanation functionality.
- Implemented statement and branch testing using Django's testing framework.
- Generated and analyzed code coverage reports using coverage.py.
- Verified application behavior through automated test execution and coverage analysis.
- Documented static testing findings, white-box testing results, and coverage report results.
- Assisted with project coordination, testing review, and presentation preparation.
- Prepared white-box testing and static testing presentation materials.

## 3. Deliverables

### Victoria Salomon

| Deliverable                          | Location                                             |
| ------------------------------------ | ---------------------------------------------------- |
| Test Plan                            | `docs/TEST_PLAN.md`                                  |
| Black-Box Testing                    | `docs/BLACK_BOX_TESTING.md`                          |
| Defect Reports                       | `docs/DEFECT_REPORTS.md`                             |
| AI-Assisted Testing                  | `docs/AI_PROMPTS.md`                                 |
| Test Summary                         | `docs/TEST_SUMMARY.md`                               |
| Frontend Corrections                 | `frontend-react/src/components/PatientDashboard.tsx` |
| Initial Testing Evidence             | `evidence/screenshots/`                              |
| Confirmation and Regression Evidence | `evidence/defect-retesting/`                         |

### Ingrid Arenas

|  Deliverable	  |    Location    |
| --------------- | -------------- |  
| Static Testing Report | docs/STATIC_TESTING_REPORT.md | 
| White-Box Testing Report	| docs/WHITE_BOX_TESTING.md | 
| Coverage Report	| docs/COVERAGE_REPORT.md | 
| Automated Test Suite	| backend/core/tests.py | 
| Coverage Evidence	| evidence/screenshots/CoverageReport.png | 
| Static Testing Evidence	| evidence/screenshots/ | 
| Presentation Slides	 | presentation/ | 
## 4. GitHub Contributions

## 5. GitHub Contributions

### Victoria Salomon

- **Branch:** `testing/black-box-defects`
- **Pull Request:** [PR #14 — Black-box testing, defect corrections and QA documentation](https://github.com/Ilikemyhome/rxTrack/pull/14)

| Commit ID | Description                                                           |
| --------- | --------------------------------------------------------------------- |
| `711451f` | Fix prescription search empty state and Remy session handling         |
| `0bd5a12` | Add black-box testing and defect reports                              |
| `14ea835` | Add test plan, AI testing log, test summary and partner contributions |
| `da5338a` | Add black-box, confirmation and regression testing evidence           |
| `0961e5f` | Finalize AI-assisted testing evaluation records                       |

### Ingrid Arenas

Commits:

- Added automated authentication tests
- Added signup and patient matching tests
- Added AI explanation endpoint tests
- Added static testing documentation
- Added white-box testing documentation
- Generated and documented coverage results
- Corrected Flake8 findings and formatting issues

Pull Request:

PR # 4bee27b - Static testing, white-box testing, and coverage documentation

## 5. Presentation Responsibilities

### Victoria Salomon

- Test objectives and testing approach.
- Black-box testing techniques and execution.
- Defect discovery and root cause analysis.
- Source-code corrections.
- Confirmation and regression testing demonstration.
- AI-assisted testing.
- Black-box testing results and quality assessment.

### Ingrid Arenas

- Application overview and project introduction.
- Static testing process and findings.
- White-box testing methodology.
- Statement and branch testing results.
- Coverage report analysis.
- Technical quality assessment.
- Final conclusions and project outcomes.
