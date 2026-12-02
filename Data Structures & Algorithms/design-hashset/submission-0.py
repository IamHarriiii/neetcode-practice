class MyHashSet:

    def __init__(self):
        self.size = 1009
        self.buckets = [[] for _ in range(self.size)]
    
    def hash(self, key):
        return key % self.size
    
    def contains(self, key: int) -> bool:
        index = self.hash(key)
        return key in self.buckets[index]

    def add(self, key: int) -> None:
        if not self.contains(key):
            self.buckets[self.hash(key)].append(key)

    def remove(self, key: int) -> None:
        if self.contains(key):
            self.buckets[self.hash(key)].remove(key)

# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)