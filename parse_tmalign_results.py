import re
import glob
import csv
import os

out_file = "tmalign_summary.csv"

with open(out_file, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow([
        "UniProt",
        "Aligned_Length",
        "RMSD",
        "TMscore_ref",
        "TMscore_other",
        "SeqID"
    ])

    for file in glob.glob("results/*_tmalign.txt"):
        uniprot = os.path.basename(file).split("_")[0]

        with open(file) as fh:
            text = fh.read()

        try:
            aligned = re.search(r"Aligned length=\s+(\d+)", text).group(1)
            rmsd = re.search(r"RMSD=\s+([\d\.]+)", text).group(1)
            tms_ref = re.search(
                r"TM-score=\s+([\d\.]+)\s+\(if normalized by length of Chain_1",
                text
            ).group(1)
            tms_other = re.search(
                r"TM-score=\s+([\d\.]+)\s+\(if normalized by length of Chain_2",
                text
            ).group(1)
            seqid = re.search(
                r"Seq_ID=n_identical/n_aligned=\s+([\d\.]+)",
                text
            ).group(1)

            writer.writerow([uniprot, aligned, rmsd, tms_ref, tms_other, seqid])

        except:
            pass

print("Saved:", out_file)
