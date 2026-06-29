class Jar:
    def __init__(self, capacity=12):
        # Check if capacity is valid (must be non-negative)
        if capacity < 0:
            raise ValueError("Capacity cannot be negative")

        self._capacity = capacity
        self._size = 0

    def __str__(self):
        # Multiply the cookie emoji string by the number of cookies
        return "🍪" * self.size

    def deposit(self, n):
        if n + self.size > self.capacity:
            raise ValueError("Too many cookies! They won't fit.")

        self._size += n

    def withdraw(self, n):
        if self.size - n < 0:
            raise ValueError("Not enough cookies in the jar to withdraw.")

        self._size -= n

    @property
    def capacity(self):
        return self._capacity

    @property
    def size(self):
        return self._size