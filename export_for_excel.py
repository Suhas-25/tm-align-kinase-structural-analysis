import re
import glob
import csv
import os

out_file = "TMALIGN_EXCEL_EXPORT.csv"

with open(out_file, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow([
        "exp_pdb",
        "alpha_pdb",
        "aligned_length",
        "RMSD",
        "TM_score"
    ])

    for file in glob.glob("results/*_tmalign.txt"):
        with open(file) as fh:
            text = fh.read()

        # extract PDB names
        exp = re.search(r"Name of Chain_1:\s+(\S+)", text)
        af  = re.search(r"Name of Chain_2:\s+(\S+)", text)

        aligned = re.search(r"Aligned length=\s+(\d+)", text)
        rmsd = re.search(r"RMSD=\s+([\d\.]+)", text)
        tm = re.search(
            r"TM-score=\s+([\d\.]+)\s+\(if normalized by length of Chain_1",
            text
        )

        if exp and af and aligned and rmsd and tm:
            writer.writerow([
                exp.group(1),
                af.group(1),
                aligned.group(1),
                rmsd.group(1),
                tm.group(1)
            ])

print("Excel-ready file saved:", out_file)
