# Online Student Management System (`OSMS`) — Software Engineering Lab Exam

All Jira project management artifacts and Git/Python/testing deliverables integrated in one repository.

## 1. Jira Project Management (Tasks 1–4)
- **Jira Board:** https://liuldemissie5.atlassian.net/jira/software/projects/OSMS/boards/37
- **Backlog:** https://liuldemissie5.atlassian.net/jira/software/c/projects/OSMS/boards/37/backlog
- **Sprint Report:** https://liuldemissie5.atlassian.net/jira/software/c/projects/OSMS/boards/37/reports/sprint-retrospective?sprint=38

### Configured Items
- **Project:** `Online Student Management System` (`OSMS`, Company-managed Scrum)
- **Roles & Lead:** Project Lead `Liul Demissie (liuldemissie5@gmail.com)`; roles `Project Manager`, `Developer`, `Tester` with `OSMS Permission Scheme`
- **Epics (`OSMS-1`–`OSMS-3`):** User Authentication & Profiles, Course Registration & Enrollment, Grades & Academic Records
- **User Stories (`OSMS-4`–`OSMS-8`), Technical Tasks (`OSMS-9`–`OSMS-11`), Bugs (`OSMS-12`–`OSMS-13`)**
- **Board & Workflow:** `Open` → `To Do` → `In Progress` → `Code Review` → `Testing` → `Done`
- **Sprint:** `OSMS Sprint 1 - Core MVP` (2 weeks, completed with Sprint Report)

## 2. Version Control & Python Testing (Tasks 5–8)
- `calculator.py`: Implements `add(a, b)` (with type validation and precision rounding) and `subtract(a, b)`.
- `test_calculator.py`: `unittest` / `pytest` test suite for `add` and `subtract`.
- **Two Email Identities:** Commits authored by `Developer One <dev1@example.com>` and `Tester Two <dev2@example.com>`.
- **Branches & Merge Conflict:** Includes `feature/addition-tests`, `feature/subtraction`, `conflict-branch-a`, and `conflict-branch-b`, with a resolved merge conflict on `main`.

### Run Tests
```powershell
python -m pytest -v
# or
python -m unittest -v
```
