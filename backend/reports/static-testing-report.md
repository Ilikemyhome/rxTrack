# Static Testing Report

## Manual Code Review

### File Reviewed
`api/views.py`

### Findings

| Finding | Recommendation | Status |
|----------|----------|----------|
| trailing whitespace | Remove whitespace | Fixed |
| unexpected spaces around keyword / parameter equals | Remove unexpected whitespaces | Fixed |
| 'datetime.timedelta' imported but unused | Remove import | Fixed |
| line too long (96 > 79 characters) | Format line | Fixed |
| expected 2 blank lines, found 1 | Add blank line | Fixed |
| too many blank lines (2) | Remove extra blank lines | Fixed |

---

## Automated Static Analysis

### Tool Used
Flake8

### Command

```bash
flake8 .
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
![After fixing/formating based on flake8 recomendations](screenshots/after-flake8.png)