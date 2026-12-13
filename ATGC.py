dna = input("Enter DNA sequence: ").strip().upper()

a = dna.count("A")
t = dna.count("T")
g = dna.count("G")
c = dna.count("C")
total = a + t + g + c

if total == 0 or total != len(dna):
    print("Invalid sequence! Use only A, T, G, and C.")
else:
    gc_percent = ((g + c) / total) * 100
    print(f"Length: {total} bp | A:{a} T:{t} G:{g} C:{c}")
    print(f"GC Content: {gc_percent:.2f}%")
    