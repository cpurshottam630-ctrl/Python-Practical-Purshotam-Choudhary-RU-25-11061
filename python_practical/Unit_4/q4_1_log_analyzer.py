# Name: <Your Name>
# Roll Number: <Your Roll No>
# Unit: 4 | Question: 4.1 - Multi-File Log Analyzer & Report Generator
import random
import re
from collections import Counter
from datetime import datetime, timedelta

LEVELS = ("INFO", "WARNING", "ERROR")
MESSAGES = {
    "INFO": ["User login successful", "Request completed in 120ms",
             "Cache refreshed successfully", "Service started on port 8080"],
    "WARNING": ["Disk usage above 80 percent", "Slow database query detected",
                "Retrying connection to server"],
    "ERROR": ["Database connection failed", "Request timeout on server",
              "Null pointer in payment service"],
}


def generate_log(path, lines=24):
    random.seed(7)
    t = datetime(2026, 1, 15, 9, 0, 0)
    with open(path, "w") as f:                     # write mode
        for _ in range(lines):
            t += timedelta(seconds=random.randint(5, 300))
            level = random.choices(LEVELS, weights=[6, 3, 2])[0]
            f.write(f"{t:%Y-%m-%d %H:%M:%S} {level} {random.choice(MESSAGES[level])}\n")


def analyze(path):
    total_lines = total_words = total_chars = 0
    severity = Counter()
    words = Counter()
    with open(path, "r") as f:                     # read mode
        for line in f:
            total_lines += 1
            total_chars += len(line)
            tokens = line.split()
            total_words += len(tokens)
            for lv in LEVELS:
                if lv in tokens:
                    severity[lv] += 1
            # frequent words: only message text, lowercase alphabetic words
            message = " ".join(tokens[3:])
            words.update(re.findall(r"[a-z]+", message.lower()))
    return total_lines, total_words, total_chars, severity, words.most_common(5)


def main():
    generate_log("server.log")
    lines, words, chars, severity, top5 = analyze("server.log")

    with open("report.txt", "w") as r:
        r.write("SERVER LOG REPORT\n" + "=" * 30 + "\n")
        r.write(f"Total lines      : {lines}\n")
        r.write(f"Total words      : {words}\n")
        r.write(f"Total characters : {chars}\n\nSeverity counts:\n")
        for lv in LEVELS:
            r.write(f"  {lv:<8}: {severity[lv]}\n")
        r.write("\nTop 5 frequent words:\n")
        for i, (w, c) in enumerate(top5, 1):
            r.write(f"  {i}. {w:<12} {c}\n")

    with open("audit.txt", "a") as a:              # append mode
        a.write(f"Report generated at {datetime.now():%Y-%m-%d %H:%M:%S}\n")

    print(open("report.txt").read())
    print("Files written: server.log, report.txt, audit.txt")


if __name__ == "__main__":
    main()
