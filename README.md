# Online Student Management System (`OSMS`) — Software Engineering Lab Exam

**One-Stop Repository:** https://github.com/liuldemissie5-lgtm/osms-lab-exam

All Jira project management links, complete exam instructions (Tasks 1–8), Python code, unit/pytest tests, and Git branch/merge-conflict history are integrated in this repository.

---

## Quick Links (Jira `OSMS` Project)
- **Jira Board:** https://liuldemissie5.atlassian.net/jira/software/projects/OSMS/boards/37
- **Backlog:** https://liuldemissie5.atlassian.net/jira/software/c/projects/OSMS/boards/37/backlog
- **Sprint Report:** https://liuldemissie5.atlassian.net/jira/software/c/projects/OSMS/boards/37/reports/sprint-retrospective?sprint=38

---

## Part 1: Project Management Using Jira (Tasks 1–4)

### Task 1: Project Creation, Roles, Permissions & Team Setup
- **Project Name:** `Online Student Management System`
- **Project Key:** `OSMS` (Company-managed Scrum, Project ID `10036`)
- **Project Lead:** Liul Demissie (`liuldemissie5@gmail.com`)
- **Objectives & Description:** Centralized platform for student registration, course enrollment, grading, and attendance tracking.
- **Roles & Team Responsibilities (`OSMS Permission Scheme`):**
  - **Project Manager:** Liul Demissie (`liuldemissie5@gmail.com`) — sprint planning, backlog prioritization, and reporting.
  - **Developer:** Liul Demissie, Abraham, Ethiopia Life — implementation, code review, and bug fixes.
  - **Tester:** Ribka Gezahagn — test cases, QA verification, and bug reporting.

### Task 2: Components, Epics, User Stories, Technical Tasks & Bugs
- **Components:** `Authentication & Profiles`, `Course Management & Enrollment`, `Grading & Academic Records`
- **3 Epics:**
  - `OSMS-1`: User Authentication & Profiles
  - `OSMS-2`: Course Registration & Enrollment
  - `OSMS-3`: Grades & Academic Records
- **5 User Stories** *(each configured with Requirements, Acceptance Criteria, Priority, Labels, Components, Due Date, Assignee, and Story Points)*:
  - `OSMS-4`: Student Registration and Profile Setup (5 SP, High, Liul Demissie)
  - `OSMS-5`: Role-Based Login and Password Reset (3 SP, Highest, Abraham)
  - `OSMS-6`: Browse Course Catalog and Search (3 SP, Medium, Ethiopia Life)
  - `OSMS-7`: Student Course Enrollment and Drop (5 SP, High, Liul Demissie)
  - `OSMS-8`: View Semester Grades and GPA Summary (5 SP, High, Ribka Gezahagn)
- **3 Technical Tasks:**
  - `OSMS-9`: Set up PostgreSQL Database Schema for OSMS
  - `OSMS-10`: Implement REST API Endpoints for Course Enrollment
  - `OSMS-11`: Configure Automated GPA Calculation Service & Unit Tests
- **2 Bugs:**
  - `OSMS-12`: Duplicate Course Enrollment Allowed on Rapid Double-Click
  - `OSMS-13`: GPA Calculation Rounds Down Incorrectly for 4-Credit Courses

### Task 3: Scrum Board & Sprint Execution
- **Board Columns:** `Backlog`, `To Do`, `In Progress`, `Code Review`, `Testing`, `Done`
- **Sprint:** `OSMS Sprint 1 - Core MVP` (2 weeks)
- **Sprint Goal:** *"Deliver core user authentication, course catalog & enrollment, database setup, and resolve critical enrollment/GPA bugs."*
- **Completion:** Issues transitioned across columns; 7 items (16 SP) completed and 3 open items (5 SP) carried forward.

### Task 4: Workflow Statuses & Sprint Reports
- **Workflow (`OSMS: Software Simplified Workflow Scheme`):** `Open` → `To Do` → `In Progress` → `Code Review` → `Testing` → `Done` (with global transitions).
- **Sprint Report:** Generated at https://liuldemissie5.atlassian.net/jira/software/c/projects/OSMS/boards/37/reports/sprint-retrospective?sprint=38

---

## Part 2: Version Control & Collaboration Using Git & GitHub (Tasks 5–8)

### Files in This Repository
- `calculator.py` — `add(a, b)` (with type validation and `round(..., 10)`) and `subtract(a, b)`
- `test_calculator.py` — `unittest.TestCase` test suite (compatible with both `pytest` and `unittest`)
- `.gitignore` — excludes `__pycache__/`, `*.py[cod]`, and `.pytest_cache/`

### Task 5: Two Email Identities, Addition Function & Tests
1. **Identity 1 (`Developer One <dev1@example.com>`):** Implemented `add(a, b)` in `calculator.py` and committed to `main`.
2. **Identity 2 (`Tester Two <dev2@example.com>`):** Created `test_calculator.py` on `feature/addition-tests` to test `add()`.

### Task 6: Push, Verify Identities, Pull Request & Merge
1. Pushed contributions to GitHub and verified both email identities in commit history:
   ```powershell
   git log --format="%h %an <%ae> %s"
   ```
2. Merged `feature/addition-tests` into `main`.

### Task 7: Subtraction Function & Tests (Identity 2)
1. Created branch `feature/subtraction` using `Tester Two <dev2@example.com>`.
2. Added `subtract(a, b)` to `calculator.py` and subtraction tests to `test_calculator.py`, then merged into `main` and pushed to GitHub.

### Task 8: Generate & Resolve Merge Conflict
1. Created `conflict-branch-a` (modified `add()` with `round(a + b, 10)`) and `conflict-branch-b` (modified `add()` with `isinstance` type validation).
2. Merged `conflict-branch-a` into `main`, then merged `conflict-branch-b` to trigger a merge conflict in `calculator.py`.
3. Resolved the conflict by combining both improvements, committed on `main`, and pushed all branches to GitHub.

### How to Run the Tests Locally
```powershell
git clone https://github.com/liuldemissie5-lgtm/osms-lab-exam.git
cd osms-lab-exam
python -m pytest -v
# or
python -m unittest -v
```
