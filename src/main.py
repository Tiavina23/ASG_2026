from fastq import read_fastq
from kmer import kmers
from histogram import count_kmers
from bloom import BloomFilter
from assembler import extend
from histogram import plot_hist


def solid_kmers(counts, threshold=2):
    return {k for k, v in counts.items() if v >= threshold}


def main():

    reads = read_fastq("data/toy.fastq")

    print("READS:", reads)

    counts = count_kmers(reads, 3)

    print("KMER COUNT:", counts)

    plot_hist(counts)

    solids = solid_kmers(counts, 2)

    bf = BloomFilter()

    for k in solids:
        bf.add(k)

    print("ASSEMBLY TEST:")

    seed = list(solids)[0]

    contig = extend(seed, bf)

    print("CONTIG:", contig)


if __name__ == "__main__":
    main()