# Internship Application System — Test Suite

A Python + SQLite project that tests an internship application portal using **Black Box (ECP + BVA)** and **White Box** testing techniques.

---

## Project Structure

```
se_72/
├── internship.py       # BCE architecture (Boundary, Control, Entity)
├── test_cases.py       # All 15 black box + 20 white box test cases
├── db/
│   └── setup_db.py     # Seeds the database with students & internships
└── internship.db       # Auto-generated SQLite database
```

---

## Setup

```bash
python3 db/setup_db.py   # Create and seed the database
python3 test_cases.py    # Run all tests
```

---

## Test Coverage

### Black Box — 15 Test Cases (ECP + BVA)

| Type | Cases | What's tested |
|---|---|---|
| ECP Valid | TC01, TC07–TC11 | Valid submissions, application count 1–5 |
| ECP Invalid | TC02, TC12–TC15 | Duplicate, no resume, bad student ID, empty cover letter |
| BVA Boundary | TC03–TC06, TC11 | On/before start date, on/after deadline, max count |

### White Box — 20 Test Cases

| Type | Cases | What's tested |
|---|---|---|
| Statement | WB01–WB05 | Every line of `apply()` is executed |
| Branch | WB06–WB10 | Every if/else branch taken |
| Loop | WB11–WB14 | Count at 0, mid, max-1, and max |
| Path | WB15–WB20 | Full happy path + every early-exit node |

---

## Architecture

The system follows the **BCE pattern**:

- **Boundary** — `ApplicationUI` simulates a web form
- **Control** — `ApplicationController` runs all validation logic
- **Entity** — `StudentEntity`, `InternshipEntity`, `ApplicationEntity` handle DB access

---

## Validation Rules (in order)

1. Student must exist
2. Student must have a resume uploaded
3. Internship must exist
4. Date must be in `YYYY-MM-DD` format
5. Apply date must be within internship's start–end range
6. Student must have fewer than 5 total applications
7. Student must not have already applied to this internship
8. Cover letter must not be blank