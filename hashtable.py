class HashTable:
    def __init__(self):
        self.collection = {}

    def hash(self, key):
        # Sum of Unicode values
        return sum(ord(char) for char in key)

    def add(self, key, value):
        hashed_key = self.hash(key)

        # If hash doesn't exist, create new nested dictionary
        if hashed_key not in self.collection:
            self.collection[hashed_key] = {}

        # Add/update key-value pair inside nested dict
        self.collection[hashed_key][key] = value

    def remove(self, key):
        hashed_key = self.hash(key)

        # Check if hash and key exist
        if hashed_key in self.collection:
            if key in self.collection[hashed_key]:
                del self.collection[hashed_key][key]

                # Optional: clean up empty bucket
                if not self.collection[hashed_key]:
                    del self.collection[hashed_key]

    def lookup(self, key):
        hashed_key = self.hash(key)

        # Return value if exists
        if hashed_key in self.collection:
            return self.collection[hashed_key].get(key)

        return None