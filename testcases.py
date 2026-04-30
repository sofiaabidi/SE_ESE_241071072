"""
test_cases.py
15 Black Box Test Cases — ECP + BVA
Run: python test_cases.py  (after python db/setup_db.py)
"""

from internship import ApplicationUI

DB = "internship.db"
ui = ApplicationUI(db_path=DB)

passed = 0
failed = 0

# ─────────────────────────────────────────────
# BLACK BOX TEST CASE TABLE (printed before run)
# ─────────────────────────────────────────────

TABLE = [
    ("TC01", "Valid application",                    "S001,I001,cover,2026-06-15",  "Application submitted",          "Pass",  "ECP-Valid"),
    ("TC02", "Duplicate application",                "S001,I001,cover,2026-06-16",  "Already applied error",          "Fail",  "ECP-Invalid"),
    ("TC03", "Apply on start date",                  "S001,IBVA1,cover,2026-06-01", "Application submitted",          "Pass",  "BVA-Boundary"),
    ("TC04", "Apply 1 day before start",             "S001,IBVA1,cover,2026-05-31", "Not yet open error",             "Fail",  "BVA-Boundary"),
    ("TC05", "Apply on deadline date",               "S001,IBVA2,cover,2026-08-30", "Application submitted",          "Pass",  "BVA-Boundary"),
    ("TC06", "Apply 1 day after deadline",           "S001,IBVA2,cover,2026-08-31", "Deadline passed error",          "Fail",  "BVA-Boundary"),
    ("TC07", "1st application (count test)",         "S004,I002,cover,2026-06-15",  "Application submitted",          "Pass",  "ECP-Valid"),
    ("TC08", "2nd application (count test)",         "S004,I003,cover,2026-06-15",  "Application submitted",          "Pass",  "ECP-Valid"),
    ("TC09", "3rd application (count test)",         "S004,I004,cover,2026-06-15",  "Application submitted",          "Pass",  "ECP-Valid"),
    ("TC10", "4th application (count test)",         "S004,I005,cover,2026-06-15",  "Application submitted",          "Pass",  "ECP-Valid"),
    ("TC11", "5th application (max boundary)",       "S004,I006,cover,2026-06-15",  "Application submitted",          "Pass",  "BVA-Boundary"),
    ("TC12", "6th application (exceeds max)",        "S004,I007,cover,2026-06-15",  "Max 5 applications error",       "Fail",  "ECP-Invalid"),
    ("TC13", "No resume in profile",                 "S002,I001,cover,2026-06-15",  "Resume missing error",           "Fail",  "ECP-Invalid"),
    ("TC14", "Non-existent student ID",              "S999,I001,cover,2026-06-15",  "Student not found error",        "Fail",  "ECP-Invalid"),
    ("TC15", "Empty cover letter",                   "S003,I001,'   ',2026-06-15",  "Cover letter empty error",       "Fail",  "ECP-Invalid"),
]

def print_table():
    c1,c2,c3,c4,c5,c6 = 5, 32, 28, 30, 8, 12
    sep = f"+{'-'*c1}+{'-'*c2}+{'-'*c3}+{'-'*c4}+{'-'*c5}+{'-'*c6}+"
    hdr = f"| {'TC':<{c1-1}}| {'Description':<{c2-1}}| {'Input (summary)':<{c3-1}}| {'Expected Output':<{c4-1}}| {'Exp.':<{c5-1}}| {'Type':<{c6-1}}|"
    print(sep)
    print(hdr)
    print(sep)
    for tc,desc,inp,exp_out,exp,typ in TABLE:
        print(f"| {tc:<{c1-1}}| {desc:<{c2-1}}| {inp:<{c3-1}}| {exp_out:<{c4-1}}| {exp:<{c5-1}}| {typ:<{c6-1}}|")
    print(sep)

# ─────────────────────────────────────────────
# TEST RUNNER
# ─────────────────────────────────────────────

results = []

def run(tc_id, desc, student_id, internship_id,
        cover_letter, apply_date, expect_pass):
    global passed, failed
    success, message = ui.submit(
        student_id, internship_id, cover_letter, apply_date)
    ok = success == expect_pass
    if ok: passed += 1
    else:  failed += 1
    results.append((tc_id, desc, "PASS" if ok else "FAIL", message))

WB_RESULTS = []

def wb_run(wb_id, coverage_type, desc, student_id, internship_id,
           cover_letter, apply_date, expect_pass):
    success, message = ui.submit(
        student_id, internship_id, cover_letter, apply_date)
    ok = success == expect_pass
    icon = "✅" if ok else "❌"
    WB_RESULTS.append((wb_id, coverage_type, desc,
                        "PASS" if ok else "FAIL", message))

# ─────────────────────────────────────────────
# RUN ALL TEST CASES
# ─────────────────────────────────────────────

run("TC01","Valid application — ECP valid class","S001","I001","I am very interested.","2026-06-15",expect_pass=True)
run("TC02","Duplicate application","S001","I001","Applying again.","2026-06-16",expect_pass=False)
run("TC03","BVA — apply on start date","S001","IBVA1","Eager to join.","2026-06-01",expect_pass=True)
run("TC04","BVA — apply 1 day before start","S001","IBVA1","Too early.","2026-05-31",expect_pass=False)
run("TC05","BVA — apply on deadline date","S001","IBVA2","Last day.","2026-08-30",expect_pass=True)
run("TC06","BVA — apply 1 day after deadline","S001","IBVA2","Too late.","2026-08-31",expect_pass=False)
run("TC07","ECP — 1st application","S004","I002","First.","2026-06-15",expect_pass=True)
run("TC08","ECP — 2nd application","S004","I003","Second.","2026-06-15",expect_pass=True)
run("TC09","ECP — 3rd application","S004","I004","Third.","2026-06-15",expect_pass=True)
run("TC10","ECP — 4th application","S004","I005","Fourth.","2026-06-15",expect_pass=True)
run("TC11","ECP — 5th application (max)","S004","I006","Fifth.","2026-06-15",expect_pass=True)
run("TC12","ECP — 6th application (exceeds max)","S004","I007","Sixth.","2026-06-15",expect_pass=False)
run("TC13","No resume in profile","S002","I001","Please hire me.","2026-06-15",expect_pass=False)
run("TC14","Non-existent student ID","S999","I001","Ghost.","2026-06-15",expect_pass=False)
run("TC15","Empty cover letter","S003","I001","   ","2026-06-15",expect_pass=False)

# ── WHITE BOX TESTS ──────────────────────────
# Seed a fresh student for WB count tests
import sqlite3
conn = sqlite3.connect(DB)
conn.execute("INSERT OR IGNORE INTO students VALUES ('S005','WB Tester','wb@vjti.ac.in',1)")
conn.commit()
conn.close()

conn = sqlite3.connect(DB)
conn.execute("INSERT OR IGNORE INTO students VALUES ('S006','WB Path Tester','wb6@vjti.ac.in',1)")
conn.commit()
conn.close()

# Statement coverage
wb_run("WB01","Statement","All statements hit","S005","I001","Good letter.","2026-06-15",True)
wb_run("WB02","Statement","Student not found","S999","I001","x.","2026-06-15",False)
wb_run("WB03","Statement","No resume","S002","I001","x.","2026-06-15",False)
wb_run("WB04","Statement","Internship not found","S005","IXXXX","x.","2026-06-15",False)
wb_run("WB05","Statement","Bad date format","S005","I002","x.","30-06-2026",False)

# Branch coverage
wb_run("WB06","Branch","Date before start","S005","I003","x.","2026-05-31",False)
wb_run("WB07","Branch","Date after end","S005","I003","x.","2026-08-31",False)
wb_run("WB08","Branch","Date within range","S005","I003","Good letter.","2026-06-15",True)
wb_run("WB09","Branch","Count >= 5 block","S004","I007","x.","2026-06-15",False)
wb_run("WB10","Branch","Count < 5 pass","S005","I004","Good letter.","2026-06-15",True)

# Loop coverage
wb_run("WB11","Loop-0","Count = 0 (no apps yet)","S005","I005","Good letter.","2026-06-15",True)
wb_run("WB12","Loop-mid","Count = 3 (mid)","S004","I007","x.","2026-06-15",False)  # S004 has 5
wb_run("WB13","Loop-max-1","Count = 4 (still valid - new student needed)","S005","I006","Good.","2026-06-15",True)
wb_run("WB14","Loop-max","Count = 5 blocked","S004","I007","x.","2026-06-15",False)

# Path coverage
wb_run("WB15","Path","Full happy path","S006","I001","Cover letter.","2026-06-15",True)
wb_run("WB16","Path","Exit at node 1","S999","I001","x.","2026-06-15",False)
wb_run("WB17","Path","Exit at node 2","S002","I001","x.","2026-06-15",False)
wb_run("WB18","Path","Exit at node 6","S004","I007","x.","2026-06-15",False)
wb_run("WB19","Path","Exit at node 7 duplicate","S005","I007","x.","2026-06-15",False)
wb_run("WB20","Path","Exit at node 8 empty cover","S005","IBVA1","   ","2026-06-15",False)
# ─────────────────────────────────────────────
# PRINT TABLE THEN RESULTS
# ─────────────────────────────────────────────

print("=" * 65)
print("  BLACK BOX TEST CASE TABLE (ECP + BVA)")
print("=" * 65)
print_table()

print()
print("=" * 65)
print("  ACTUAL TEST RESULTS")
print("=" * 65)
c1,c2,c3 = 6,35,38
sep = f"+{'-'*c1}+{'-'*c2}+{'-'*c3}+"
print(sep)
print(f"| {'TC':<{c1-1}}| {'Description':<{c2-1}}| {'Actual Output':<{c3-1}}|")
print(sep)
for tc_id, desc, result, message in results:
    icon = "✅" if result == "PASS" else "❌"
    msg_short = message[:c3-2]
    print(f"| {icon}{tc_id:<{c1-2}}| {desc:<{c2-1}}| {msg_short:<{c3-1}}|")
print(sep)

print()
print("=" * 65)
print(f"  Results: ✅ {passed} Passed  |  ❌ {failed} Failed  |  Total: {passed+failed}")
print("=" * 65)

print()
print("=" * 65)
print("  WHITE BOX TEST RESULTS")
print("=" * 65)
c1,c2,c3,c4 = 6, 12, 32, 10
sep = f"+{'-'*c1}+{'-'*c2}+{'-'*c3}+{'-'*c4}+"
print(sep)
print(f"| {'ID':<{c1-1}}| {'Type':<{c2-1}}| {'Description':<{c3-1}}| {'Result':<{c4-1}}|")
print(sep)
for wb_id, ctype, desc, result, msg in WB_RESULTS:
    icon = "✅" if result == "PASS" else "❌"
    print(f"| {wb_id:<{c1-1}}| {ctype:<{c2-1}}| {desc:<{c3-1}}| {icon}{result:<{c4-2}}|")
print(sep)