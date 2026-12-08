class MyCircularQueue:

    def __init__(self, k: int):
        self.k = k
        self.buffer = [None]*k
        self.size = 0
        self.front_idx = 0

    def enQueue(self, value: int) -> bool:
        if self.size == self.k:
            # print("failed enqueue")
            return False
        self.buffer[(self.front_idx+self.size) % self.k] = value
        self.size += 1
        # print(f"enqueue({value}): {self.buffer}, f={self.front_idx}, s={self.size}")
        return True

    def deQueue(self) -> bool:
        if self.size == 0:
            # print("failed deque")
            return False
        value = self.buffer[self.front_idx]
        self.front_idx = (self.front_idx+1) % self.k
        self.size -= 1
        # print(f"dequeue(): {self.buffer}, f={self.front_idx}, s={self.size}")
        return True

    def Front(self) -> int:
        # print("front")
        return self.buffer[self.front_idx] if self.size > 0 else -1

    def Rear(self) -> int:
        # print("rear")
        return self.buffer[(self.front_idx + self.size-1)%self.k] if self.size > 0 else -1

    def isEmpty(self) -> bool:
        return self.size == 0

    def isFull(self) -> bool:
        return self.size == self.k


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()