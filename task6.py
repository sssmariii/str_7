class BinaryHeap:
    def __init__(self):
        self.heapList = [0]
        self.currentSize = 0

    def insert(self, k):
        self.heapList.append(k)
        self.currentSize += 1
        self.percUp(self.currentSize)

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



class PriorityQueue:
    def __init__(self):
        
        self.heap = BinaryHeap()

    def enqueue(self, item):
       
        self.heap.insert(item)

    def dequeue(self):
        
        return self.heap.delMin()

    def is_empty(self):
        return self.heap.currentSize == 0


# Тестирование
if __name__ == "__main__":
    pq = PriorityQueue()
    
    print("Добавляем элементы:")
    pq.enqueue(10)
    pq.enqueue(5)
    pq.enqueue(30)
    pq.enqueue(20)
    
    print("Извлекаем из очереди (min-heap извлекает минимум первым):")
    
    print("1-й:", pq.dequeue())
   
    print("2-й:", pq.dequeue())
  
    print("3-й:", pq.dequeue())
    
    print("4-й:", pq.dequeue())
    
    print("Очередь пуста?", pq.is_empty())