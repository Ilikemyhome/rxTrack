# rxTrack Coverage Report

## Coverage Information

- **Coverage Tool:** coverage.py
- **Command Used:** `coverage run manage.py`
- **Coverage Report Date:** November 2026
- **Coverage Report Location:** `backend/coverage_report.txt`
- **Coverage Report Screenshot:** `backend/reports/screenshots/CoverageReport.png`

---

## Summary

| Metric | Value |
|----------|----------|
| Total Statements | 517 |
| Missed Statements | 164 |
| Overall Coverage | 68% |

---

## Module Coverage

| Module | Coverage |
|----------|----------|
| `api/views.py` | 50% |
| `api/views_ai.py` | 54% |
| `core/models.py` | 90% |
| `core/serializers.py` | 45% |
| `core/views.py` | 63% |
| `core/tests.py` | 100% |
| `insurance_codes/interpreter.py` | 16% |

---

## Highlights

- Authentication workflows tested
- Patient matching logic tested
- Signup validation tested
- Login validation tested
- AI prescription explanation endpoint tested
- Model coverage achieved at 90%
- Overall project coverage achieved at 68%

---

## Conclusion

The automated test suite achieved **68% overall code coverage**.

Core application workflows, including authentication, patient matching, signup validation, login validation, and AI-powered prescription explanation functionality, were successfully exercised through automated testing.

Coverage was strongest within the application's data models, achieving **90% coverage**, while additional testing opportunities remain within the insurance interpretation and API layers.

The results demonstrate that the most critical application workflows are functioning as expected while identifying areas that would benefit from additional automated tests in future development iterations.