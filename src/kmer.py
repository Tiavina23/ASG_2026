def kmers(seq, k):
    return [seq[i:i+k] for i in range(len(seq)-k+1)]
def solid_kmers(counts, threshold=2):
    return {k for k, v in counts.items() if v >= threshold}

if __name__ == "__main__":
    print(kmers("ACGTAC", 3))