# Name: <Your Name>
# Roll Number: <Your Roll No>
# Unit: 4 | Question: 4.2 - Structured Data ETL Pipeline (CSV -> JSON, XML, HTML)
import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict

THRESHOLD = 60

RECORDS = [
    ("S01", "Aarav", "CSE", 82, "Pass"), ("S02", "Diya", "ECE", 74, "Pass"),
    ("S03", "Kabir", "CSE", 55, "Fail"), ("S04", "Meera", "MECH", 68, "Pass"),
    ("S05", "Ishaan", "ECE", 91, "Pass"), ("S06", "Anaya", "MECH", 47, "Fail"),
    ("S07", "Rohan", "CSE", 63, "Pass"), ("S08", "Tara", "ECE", 58, "Fail"),
    ("S09", "Vivaan", "MECH", 77, "Pass"), ("S10", "Zoya", "CSE", 88, "Pass"),
]


def create_csv(path):
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ID", "Name", "Branch", "Score", "Status"])
        w.writerows(RECORDS)


def read_csv(path):
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["Score"] = int(r["Score"])
    return rows


def summary(rows):
    groups = defaultdict(list)
    for r in rows:
        groups[r["Branch"]].append(r["Score"])
    scores = [r["Score"] for r in rows]
    stats = {"overall": {"count": len(scores), "mean": round(sum(scores) / len(scores), 2),
                         "min": min(scores), "max": max(scores)}}
    for g, vals in groups.items():
        stats[g] = {"count": len(vals), "mean": round(sum(vals) / len(vals), 2),
                    "min": min(vals), "max": max(vals)}
    return stats


def to_json(rows, stats, path):
    with open(path, "w") as f:
        json.dump({"summary": stats, "records": rows}, f, indent=4)


def to_xml(rows, path):
    root = ET.Element("students")
    for r in rows:
        s = ET.SubElement(root, "student", id=r["ID"])
        for key in ("Name", "Branch", "Score", "Status"):
            ET.SubElement(s, key.lower()).text = str(r[key])
    tree = ET.ElementTree(root)
    ET.indent(tree, space="  ")
    tree.write(path, encoding="utf-8", xml_declaration=True)


def to_html(rows, stats, path):
    style = ("body{font-family:Arial;margin:30px}table{border-collapse:collapse;width:70%}"
             "th{background:#2c3e50;color:#fff}th,td{border:1px solid #ccc;padding:8px;text-align:left}"
             "tr:nth-child(even){background:#f2f2f2}")
    out = [f"<html><head><title>Student Report</title><style>{style}</style></head><body>",
           f"<h2>Students scoring {THRESHOLD}+</h2><table>",
           "<tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>"]
    for r in rows:
        out.append(f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td>"
                   f"<td>{r['Score']}</td><td>{r['Status']}</td></tr>")
    out.append("</table><h3>Branch summary</h3><table><tr><th>Group</th><th>Count</th>"
               "<th>Mean</th><th>Min</th><th>Max</th></tr>")
    for g, s in stats.items():
        out.append(f"<tr><td>{g}</td><td>{s['count']}</td><td>{s['mean']}</td>"
                   f"<td>{s['min']}</td><td>{s['max']}</td></tr>")
    out.append("</table></body></html>")
    with open(path, "w") as f:
        f.write("\n".join(out))


def main():
    create_csv("students.csv")
    rows = read_csv("students.csv")
    stats = summary(rows)
    print("Summary statistics:")
    for g, s in stats.items():
        print(f"  {g:<8}{s}")

    filtered = [r for r in rows if r["Score"] >= THRESHOLD]
    print(f"\n{len(filtered)} of {len(rows)} records meet the threshold (>= {THRESHOLD}).")

    to_json(filtered, stats, "students.json")
    to_xml(filtered, "students.xml")
    to_html(filtered, stats, "students.html")
    print("Exported: students.json, students.xml, students.html")


if __name__ == "__main__":
    main()
