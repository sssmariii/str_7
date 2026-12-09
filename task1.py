class BinaryTree:
    def __init__(self, rootObj):
        self.key = rootObj
        self.leftChild = None
        self.rightChild = None

    def insertLeft(self, newNode):
        if self.leftChild is None:
            self.leftChild = BinaryTree(newNode)
        else:
            t = BinaryTree(newNode)
            t.leftChild = self.leftChild
            self.leftChild = t

    def insertRight(self, newNode):
        if self.rightChild is None:
            self.rightChild = BinaryTree(newNode)
        else:
            t = BinaryTree(newNode)
            t.rightChild = self.rightChild
            self.rightChild = t

    def getRightChild(self):
        return self.rightChild

    def getLeftChild(self):
        return self.leftChild

    def setRootVal(self, obj):
        self.key = obj

    def getRootVal(self):
        return self.key


def tokenize(expr):
    
    return expr.replace('(', ' ( ').replace(')', ' ) ').split()


def parse_unary(tokens, pos=0):

    if pos >= len(tokens):
        raise ValueError("Неожиданный конец выражения")

    token = tokens[pos]

    if token == '(':
        tree, pos = parse_expression(tokens, pos + 1)
        if pos >= len(tokens) or tokens[pos] != ')':
            raise ValueError("Ожидалась закрывающая скобка")
        return tree, pos + 1

    elif token == 'не':
        operand, pos = parse_unary(tokens, pos + 1)
        node = BinaryTree('не')
        node.leftChild = operand
        return node, pos

    elif token in ['истина', 'ложь']:
        return BinaryTree(token == 'истина'), pos + 1

    else:
        raise ValueError(f"Неизвестный токен: {token}")


def parse_expression(tokens, pos=0):

    left, pos = parse_unary(tokens, pos)

    while pos < len(tokens) and tokens[pos] in ['и', 'или']:
        op = tokens[pos]
        pos += 1
        right, pos = parse_unary(tokens, pos)
        node = BinaryTree(op)
        node.leftChild = left
        node.rightChild = right
        left = node

    return left, pos


def buildParseTree(fpexp):
    """Строит дерево синтаксического разбора для логического выражения."""
    tokens = tokenize(fpexp)
    tree, pos = parse_expression(tokens, 0)
    if pos != len(tokens):
        raise ValueError("Лишние токены после выражения")
    return tree


def evaluate(parseTree):
    """Рекурсивно вычисляет логическое выражение в дереве."""
    leftC = parseTree.getLeftChild()
    rightC = parseTree.getRightChild()

    if leftC is None and rightC is None:
        return parseTree.getRootVal()
    elif parseTree.getRootVal() == 'не':
        return not evaluate(leftC)
    elif parseTree.getRootVal() == 'и':
        return evaluate(leftC) and evaluate(rightC)
    elif parseTree.getRootVal() == 'или':
        return evaluate(leftC) or evaluate(rightC)
    else:
        raise ValueError("Неизвестный оператор: " + str(parseTree.getRootVal()))


def printexp(tree):
    """Возвращает строку логического выражения, соответствующего дереву."""
    if tree is None:
        return ''
    if tree.getLeftChild() is None and tree.getRightChild() is None:
        return 'истина' if tree.getRootVal() else 'ложь'
    elif tree.getRootVal() == 'не':
        return '(не ' + printexp(tree.getLeftChild()) + ')'
    elif tree.getRootVal() in ['и', 'или']:
        left = printexp(tree.getLeftChild())
        right = printexp(tree.getRightChild())
        return '(' + left + ' ' + tree.getRootVal() + ' ' + right + ')'
    else:
        raise ValueError("Неизвестный оператор: " + str(tree.getRootVal()))


if __name__ == "__main__":
    expr1 = "(истина и (не ложь))"
    tree1 = buildParseTree(expr1)
    print("Выражение 1:", expr1)
    print("Дерево 1 (printexp):", printexp(tree1))
    print("Значение 1:", evaluate(tree1))
    print()

    expr2 = "((истина или ложь) и (не истина))"
    tree2 = buildParseTree(expr2)
    print("Выражение 2:", expr2)
    print("Дерево 2 (printexp):", printexp(tree2))
    print("Значение 2:", evaluate(tree2))
    print()

    expr3 = "(не (истина и ложь))"
    tree3 = buildParseTree(expr3)
    print("Выражение 3:", expr3)
    print("Дерево 3 (printexp):", printexp(tree3))
    print("Значение 3:", evaluate(tree3))