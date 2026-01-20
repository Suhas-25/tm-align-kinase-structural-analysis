#!/bin/bash

AF_DIR=~/tm_align_batch/alphafold
EXP_DIR=~/tm_align_batch/experimental
OUT_DIR=~/tm_align_batch/results
LOG_DIR=~/tm_align_batch/logs

mkdir -p "$OUT_DIR" "$LOG_DIR"

for af in "$AF_DIR"/AF_*.pdb; do
    uniprot=$(basename "$af" | sed 's/AF_//' | sed 's/.pdb//')

    exp=$(ls "$EXP_DIR"/*_"$uniprot".pdb 2>/dev/null | head -n 1)

    if [[ -f "$exp" ]]; then
        out="$OUT_DIR/${uniprot}_tmalign.txt"
        TM-align "$exp" "$af" > "$out"
        echo "DONE: $uniprot"
    else
        echo "NO EXP STRUCTURE: $uniprot" >> "$LOG_DIR/missing_experimental.log"
    fi
done
