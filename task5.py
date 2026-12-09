class MaxHeap:
    def __init__(self):
        self.heapList = [0]
        self.currentSize = 0

    def insert(self, k):
        self.heapList.append(k)
        self.currentSize += 1
        self.percUp(self.currentSize)

    def percUp(self, i):
        
        while i // 2 > 0:
            if self.heapList[i] > self.heapList[i // 2]:
                self.heapList[i], self.heapList[i // 2] = self.heapList[i // 2], self.heapList[i]
            i = i // 2

    def percDown(self, i):
        
        while (i * 2) <= self.currentSize:
            mc = self.maxChild(i)
            if self.heapList[i] < self.heapList[mc]:
                self.heapList[i], self.heapList[mc] = self.heapList[mc], self.heapList[i]
            i = mc

    def maxChild(self, i):
        
        if i * 2 + 1 > self.currentSize:
            return i * 2
        else:
            if self.heapList[i * 2] > self.heapList[i * 2 + 1]:
                return i * 2
            else:
                return i * 2 + 1

    def delMax(self):
       
        if self.currentSize == 0:
            return None
        retval = self.heapList[1]
        self.heapList[1] = self.heapList[self.currentSize]
        self.heapList.pop()
        self.currentSize -= 1
        self.percDown(1)
        return retval

    def buildHeap(self, alist):
        i = len(alist) // 2
        self.currentSize = len(alist)
        self.heapList = [0] + alist[:]
        while (i > 0):
            self.percDown(i)
            i = i - 1

    def __str__(self):
        return str(self.heapList[1:])


if __name__ == "__main__":
    print(" Тест 1: Добавление элементов ")
    mh = MaxHeap()
    mh.insert(10)
    mh.insert(5)
    mh.insert(20)
    mh.insert(1)
    print("Куча после добавления (10, 5, 20, 1):", mh)
    # Наверху должен быть максимум (20)

    print("\n Тест 2: Извлечение максимума ")
    print("Извлекаем максимум:", mh.delMax())
    print("Куча после извлечения:", mh)  # 20 удален, теперь наверху 10

    print("\n Тест 3: Построение из массива ")
    mh2 = MaxHeap()
    mh2.buildHeap([3, 9, 2, 1, 4, 5])
    print("Куча из массива [3, 9, 2, 1, 4, 5]:", mh2)