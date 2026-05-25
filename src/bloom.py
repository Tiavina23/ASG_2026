# class BloomFilter:
#     def __init__(self, size=10000):
#         self.size = size
#         self.data = [0] * size

#     def add(self, item):
#         self.data[hash(item) % self.size] = 1

#     def contains(self, item):
#         return self.data[hash(item) % self.size] == 1

class BloomFilter:
    def __init__(self, size=10000):
        self.size = size
        self.data = [0] * size

    def _hashes(self, item):
        return [
            hash(item) % self.size,
            hash(item + "a") % self.size,
            hash("seed" + item) % self.size
        ]

    def add(self, item):
        for h in self._hashes(item):
            self.data[h] = 1

    def contains(self, item):
        return all(self.data[h] for h in self._hashes(item))