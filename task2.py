class TreeNode:
    def __init__(self, key, val, left=None, right=None, parent=None):
        self.key = key
        self.payload = val
        self.leftChild = left
        self.rightChild = right
        self.parent = parent

    def hasLeftChild(self):
        return self.leftChild

    def hasRightChild(self):
        return self.rightChild


class BinarySearchTree:
    def __init__(self):
        self.root = None
        self.size = 0

    def length(self):
        return self.size

    def put(self, key, val):
        if self.root:
            self._put(key, val, self.root)
        else:
            self.root = TreeNode(key, val)
            self.size += 1

    def _put(self, key, val, currentNode):
        if key < currentNode.key:
            if currentNode.hasLeftChild():
                self._put(key, val, currentNode.leftChild)
            else:
                currentNode.leftChild = TreeNode(key, val, parent=currentNode)
                self.size += 1
        elif key > currentNode.key:
            if currentNode.hasRightChild():
                self._put(key, val, currentNode.rightChild)
            else:
                currentNode.rightChild = TreeNode(key, val, parent=currentNode)
                self.size += 1
        else:
            # Пункт b: ключ уже есть — заменяем значение, новый узел не создаём
            currentNode.payload = val

    def get(self, key):
        if self.root:
            res = self._get(key, self.root)
            if res:
                return res.payload
            return None
        return None

    def _get(self, key, currentNode):
        if not currentNode:
            return None
        elif currentNode.key == key:
            return currentNode
        elif key < currentNode.key:
            return self._get(key, currentNode.leftChild)
        else:
            return self._get(key, currentNode.rightChild)


def has_no_duplicates(tree):
    """
    Пункт a: проверяет отсутствие дубликатов ключей.
    Использует стек для итеративного in-order обхода.
    """
    if tree.root is None:
        return True

    stack = []
    current = tree.root
    prev_key = None

    while stack or current:
        while current:
            stack.append(current)
            current = current.leftChild

        current = stack.pop()

        # В in-order обходе ключи идут по возрастанию,
        # поэтому дубликат сразу окажется рядом с предыдущим ключом
        if prev_key is not None and current.key == prev_key:
            return False

        prev_key = current.key
        current = current.rightChild

    return True


if __name__ == "__main__":
    bst = BinarySearchTree()

    bst.put(10, "десять")
    bst.put(5, "пять")
    bst.put(15, "пятнадцать")
    bst.put(3, "три")
    bst.put(7, "семь")

    print("Дерево без дубликатов:", has_no_duplicates(bst))  
    print("Размер дерева:", bst.length())                     

    # Добавляем дубликат ключа 5
    bst.put(5, "Новое значение пяти")
    print("\nПосле добавления дубликата ключа 5:")
    print("Значение по ключу 5:", bst.get(5))                 
    print("Размер дерева:", bst.length())                     
    print("Дерево без дубликатов:", has_no_duplicates(bst))   

    # Искусственная проверка: дерево с реальным дубликатом
    print("\nПроверка на дереве с дубликатом (вручную):")
    dup_tree = BinarySearchTree()
    dup_tree.put(10, "a")
    dup_tree.put(5, "b")
    dup_tree.put(15, "c")
    dup_tree.root.leftChild.leftChild = TreeNode(5, "дубликат", parent=dup_tree.root.leftChild)
    dup_tree.size += 1
    print("Дерево с дубликатом:", has_no_duplicates(dup_tree))  