# Static Testing Report

## Manual Code Review

### File Reviewed
`api/views.py`

### Reviewer
Ingrid Arenas Rosas

### Review Checklist

- Code readability
- Input validation
- Error handling
- Naming conventions
- Code duplication
- Maintainability
- Security considerations

### Findings

| Area | Observation | Recommendation | Status |
|--------|--------|--------|--------|
| Code Readability | Function and API view names were descriptive and easy to follow. | Continue using descriptive naming conventions. | Pass |
| Input Validation | Request data is retrieved using `request.data.get()`, reducing the likelihood of key-related exceptions. | Continue validating incoming request data before processing. | Pass |
| Error Handling | API endpoints use `try/except` blocks to handle unexpected errors. | Consider returning more user-friendly error responses where appropriate. | Pass |
| Naming Conventions | Variable and function names follow Python naming conventions and are consistent throughout the file. | No changes required. | Pass |
| Code Duplication | Similar response patterns were identified across multiple API views. | Consider moving repeated logic into helper functions during future refactoring. | Observation |
| Maintainability | Logic is organized into separate API endpoints, improving readability and future maintenance. | Continue separating business logic from view logic where possible. | Pass |
| Security Considerations | Protected endpoints require authentication before accessing patient data. | Continue enforcing authentication and access controls. | Pass |

### Summary

A manual review of `api/views.py` was conducted focusing on readability, input validation, error handling, maintainability, and security. No critical defects were identified during the review. Several opportunities for future refactoring were noted to improve maintainability and reduce duplicated code.

---

## Automated Static Analysis

### Tool Used
Flake8

### Command

```bash
flake8 core/views.py
```

### Initial Findings

- Unused imports
- Formatting inconsistencies
- Blank line violations

### Corrections Made

- Removed unused imports
- Reformatted code to meet PEP 8 standards
- Fixed spacing and line-length violations

### Final Status

Flake8 completed with no reported errors.

### Evidence

![Before Fixing](screenshots/before-flake8.png)

![After Fixing/Formatting Based on Flake8 Recommendations](screenshots/after-flake8.png)

