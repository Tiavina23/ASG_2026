def read_fastq(path):
    reads = []

    with open(path, "r") as f:
        lines = f.readlines()

        for i in range(1, len(lines), 4):
            reads.append(lines[i].strip())

    return reads


if __name__ == "__main__":
    print(read_fastq("data/toy.fastq"))