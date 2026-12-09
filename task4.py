class BinaryHeap:
    def __init__(self, limit=None):
        self.heapList = [0]
        self.currentSize = 0
        self.limit = limit

    def insert(self, k):
        if self.limit is not None and self.currentSize >= self.limit:
            self._remove_least_priority()
            
        self.heapList.append(k)
        self.currentSize += 1
        self.percUp(self.currentSize)

    def _remove_least_priority(self):
        if self.currentSize == 0:
            return
        
        max_idx = 1
        for i in range(2, self.currentSize + 1):
            if self.heapList[i] > self.heapList[max_idx]:
                max_idx = i
                
        self.heapList[max_idx] = self.heapList[self.currentSize]
        self.heapList.pop()
        self.currentSize -= 1
        self.buildHeap()

    def buildHeap(self, alist=None):
        if alist is not None:
            self.heapList = [0] + alist[:]
            self.currentSize = len(alist)
        
        i = self.currentSize // 2
        while i > 0:
            self.percDown(i)
            i -= 1

    def percUp(self, i):
        while i // 2 > 0:
            if self.heapList[i] < self.heapList[i // 2]:
                self.heapList[i], self.heapList[i // 2] = self.heapList[i // 2], self.heapList[i]
            i = i // 2

    def percDown(self, i):
        while (i * 2) <= self.currentSize:
            mc = self.minChild(i)
            if self.heapList[i] > self.heapList[mc]:
                self.heapList[i], self.heapList[mc] = self.heapList[mc], self.heapList[i]
            i = mc

    def minChild(self, i):
        if i * 2 + 1 > self.currentSize:
            return i * 2
        else:
            if self.heapList[i * 2] < self.heapList[i * 2 + 1]:
                return i * 2
            else:
                return i * 2 + 1

    def delMin(self):
        if self.currentSize == 0:
            return None
        retval = self.heapList[1]
        self.heapList[1] = self.heapList[self.currentSize]
        self.heapList.pop()
        self.currentSize -= 1
        self.percDown(1)
        return retval

    def __str__(self):
        return str(self.heapList[1:])


if __name__ == "__main__":
    heap = BinaryHeap(limit=3)
    
    heap.insert(10)
    heap.insert(5)
    heap.insert(20)
    print("Куча (10, 5, 20):", heap)
    
    heap.insert(2)
    print("Добавили 2 (лимит 3):", heap)  # 20 удален
    
    heap.insert(1)
    print("Добавили 1 (лимит 3):", heap)  # 10 удален