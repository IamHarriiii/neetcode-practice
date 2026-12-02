class MyHashMap:

    def __init__(self):
        self.size = 1009
        self.buckets = [[] for _ in range(self.size)]

    def hash(self, key):
        return key % self.size
    
    def get(self, key: int) -> int:
        index = self.hash(key)

        for k, value in self.buckets[index]:
            if k == key:
                return value
            
        return -1

    def put(self, key: int, value: int) -> None:
        bucket = self.buckets[self.hash(key)]

        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return
        
        bucket.append([key, value])

    def remove(self, key: int) -> None:
        bucket = self.buckets[self.hash(key)]

        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                return


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)