from bloom import BloomFilter


def extensions(kmer):
    return [kmer[1:] + b for b in "ACGT"]


def extend(seed, bloom):

    contig = seed
    current = seed

    while True:

        valid = []

        for nxt in extensions(current):
            if bloom.contains(nxt):
                valid.append(nxt)

        if len(valid) != 1:
            break

        current = valid[0]
        contig += current[-1]

    return contig