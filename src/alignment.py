def overlap(a, b):
    best = 0
    best_pos = (0, 0)

    for i in range(len(a)):
        for j in range(len(b)):

            k = 0

            while i+k < len(a) and j+k < len(b) and a[i+k] == b[j+k]:
                k += 1

            if k > best:
                best = k
                best_pos = (i, j)

    return best, best_pos


if __name__ == "__main__":
    print(overlap("ACGTAC", "GTACGA"))