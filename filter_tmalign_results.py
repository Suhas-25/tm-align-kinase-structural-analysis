import csv

INPUT = "tmalign_summary.csv"

good = []
partial = []
discard = []

with open(INPUT) as f:
    reader = csv.DictReader(f)
    for row in reader:
        aligned = int(row["Aligned_Length"])
        rmsd = float(row["RMSD"])
        tm = float(row["TMscore_ref"])

        if tm >= 0.5 and aligned >= 150 and rmsd <= 3.0:
            good.append(row)
        elif aligned >= 100:
            partial.append(row)
        else:
            discard.append(row)

def write_csv(name, rows):
    with open(name, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

if good:
    write_csv("GOOD_global_alignment.csv", good)
if partial:
    write_csv("PARTIAL_functional_alignment.csv", partial)
if discard:
    write_csv("DISCARD_alignment.csv", discard)

print("GOOD:", len(good))
print("PARTIAL:", len(partial))
print("DISCARD:", len(discard))
