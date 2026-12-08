class Stack:
    def __init__(self, capacity):
        if capacity < 1:
            raise ValueError("Stack capacity must be at least 1.")
        self.capacity = capacity
        self.items = [None] * capacity
        self.top = -1

    def is_empty(self):
        return self.top == -1

    def is_full(self):
        return self.top == self.capacity - 1

    def size(self):
        return self.top + 1

    def push(self, item):
        if self.is_full():
            raise OverflowError("The stack is full.")
        self.top += 1
        self.items[self.top] = item

    def pop(self):
        if self.is_empty():
            raise IndexError("The stack is empty.")
        item = self.items[self.top]
        self.items[self.top] = None
        self.top -= 1
        return item

    def peek(self):
        if self.is_empty():
            raise IndexError("The stack is empty.")
        return self.items[self.top]

    def search(self, item):
        for i in range(self.top + 1):
            if self.items[i] == item:
                return i
        return -1

    def to_list(self):
        return [self.items[i] for i in range(self.top + 1)]

    def clear(self):
        while not self.is_empty():
            self.pop()
