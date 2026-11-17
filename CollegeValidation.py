"""Check my R analysis samples with SQLite.

Usage: python3 CollegeValidation.py /path/to/Most-Recent-Cohorts-Institution.csv
Needs sql/CollegeValidation.sql and the R ID files in validation/.
"""
import csv
import sqlite3
import sys

COLUMNS = ["UNITID", "CONTROL", "UGDS", "ADM_RATE", "COSTT4_A",
           "C150_4", "PCTPELL", "DEBT_MDN", "MD_EARN_WNE_P10"]
LABELS = {"1": "Public", "2": "Private nonprofit", "3": "Private for-profit"}
SAMPLES = {
    "completion_with_adm": "completion_ids.csv",
    "completion_without_adm": "completion_no_admrate_ids.csv",
    "earnings": "earnings_ids.csv",
    "pca": "pca_ids.csv",
}


def to_number(value):
    # Suppressed or non-numeric values become missing, same as in R
    try:
        return float(value)
    except ValueError:
        return None


# 1. Load the data into SQLite
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE college (" + ", ".join(COLUMNS) + ", CONTROL_LABEL)")

with open(sys.argv[1], newline="", encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        values = [row["UNITID"], row["CONTROL"]]
        values += [to_number(row[col]) for col in COLUMNS[2:]]
        values.append(LABELS.get(row["CONTROL"]))
        db.execute("INSERT INTO college VALUES (" + ", ".join(["?"] * 10) + ")", values)

# 2. Run the SQL file (creates the sample_flags view)
db.executescript(open("sql/CollegeValidation.sql").read())

total, distinct = db.execute("SELECT COUNT(*), COUNT(DISTINCT UNITID) FROM college").fetchone()
print("Institutions:", total, "| Duplicate UNITIDs:", total - distinct)

# 3. Compare R and SQL samples by UNITID
results = []
for sample, filename in SAMPLES.items():
    with open("validation/" + filename, newline="", encoding="utf-8-sig") as f:
        r_ids = {row["UNITID"] for row in csv.DictReader(f)}
    sql_ids = {str(row[0]) for row in db.execute(f"SELECT UNITID FROM sample_flags WHERE {sample} = 1")}
    match = r_ids == sql_ids
    results.append([sample, len(r_ids), len(sql_ids), match])
    print(f"{sample}: R = {len(r_ids)}, SQL = {len(sql_ids)}, exact match = {match}")

with open("validation/sample_check.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["sample", "r_count", "sql_count", "exact_match"])
    writer.writerows(results)
