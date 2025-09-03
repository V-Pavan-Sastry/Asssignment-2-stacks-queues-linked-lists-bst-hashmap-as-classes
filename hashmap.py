class HashMap:
    def __init__(self, size=10):
        self.size = size
        self.buckets = [[] for _ in range(self.size)]

    def _hash(self, key):
        """Compute index using built-in hash and modulo."""
        return hash(key) % self.size

    def put(self, key, value):
        """Insert or update the key with the given value."""
        index = self._hash(key)
        bucket = self.buckets[index]

        for i, (k, v) in enumerate(bucket):
            if k == key:
                # Key exists, update value
                bucket[i] = (key, value)
                return

        # Key not found, append new entry
        bucket.append((key, value))

    def get(self, key):
        """Return the value associated with the key, or None if not found."""
        index = self._hash(key)
        bucket = self.buckets[index]

        for k, v in bucket:
            if k == key:
                return v
        return None  # Key not found

    def remove(self, key):
        """Remove the key-value pair if it exists."""
        index = self._hash(key)
        bucket = self.buckets[index]

        for i, (k, _) in enumerate(bucket):
            if k == key:
                del bucket[i]
                return

hmap = HashMap()

hmap.put("apple", 10)
hmap.put("banana", 20)
hmap.put("orange", 30)

print(hmap.get("banana"))  # Output: 20

hmap.put("banana", 99)     # Update existing key
print(hmap.get("banana"))  # Output: 99

hmap.remove("banana")
print(hmap.get("banana"))  # Output: None
