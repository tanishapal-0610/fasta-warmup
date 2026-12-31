import sys
import csv

def analyze_fasta(fasta_file, output_csv):
    sequences = {}
    current_id = None

    with open(fasta_file, "r") as file:
        for line in file:
            line = line.strip()
            if line.startswith(">"):
                current_id = line[1:].split()[0]
                sequences[current_id] = []
            elif current_id:
                sequences[current_id].append(line.upper())

    with open(output_csv, "w", newline="") as out:
        writer = csv.writer(out)
        writer.writerow(["Sequence_ID", "Length", "GC_Percent", "A", "T", "G", "C"])

        for seq_id, chunks in sequences.items():
            seq = "".join(chunks)
            length = len(seq)
            a, t, g, c = seq.count("A"), seq.count("T"), seq.count("G"), seq.count("C")
            gc = round(((g + c) / length) * 100, 2) if length > 0 else 0
            writer.writerow([seq_id, length, gc, a, t, g, c])

    print("Success! Output saved to:", output_csv)

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python script.py <input.fasta> <output.csv>")
    else:
        analyze_fasta(sys.argv[1], sys.argv[2])

