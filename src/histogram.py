from collections import defaultdict
import matplotlib.pyplot as plt
from kmer import kmers


def count_kmers(reads, k):
    counts = defaultdict(int)

    for r in reads:
        for kmer in kmers(r, k):
            counts[kmer] += 1

    return counts


def plot_hist(counts):
    values = list(counts.values())

    plt.hist(values, bins=10)
    plt.title("k-mer frequency")
    plt.xlabel("frequency")
    plt.ylabel("count")
    plt.show()


if __name__ == "__main__":
    from fastq import read_fastq

    reads = read_fastq("data/toy.fastq")
    counts = count_kmers(reads, 3)

    print(counts)
    plot_hist(counts)