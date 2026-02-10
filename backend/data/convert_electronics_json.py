import json
import csv

INPUT_FILE = "Electronics_5.json"
OUTPUT_FILE = "Reviews.csv"

rows_written = 0
max_rows = 5000   # limit for performance (can increase later)

with open(INPUT_FILE, "r", encoding="utf-8") as f, \
     open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as out:

    writer = csv.writer(out)
    writer.writerow(["Score", "Text"])  # required header

    for line in f:
        if rows_written >= max_rows:
            break

        review = json.loads(line)

        score = review.get("overall")
        text = review.get("reviewText")

        if score is None or text is None:
            continue

        text = text.replace("\n", " ").strip()
        if len(text) < 10:
            continue

        writer.writerow([int(score), text])
        rows_written += 1

print(f"✅ Conversion done. {rows_written} reviews saved to Reviews.csv")
