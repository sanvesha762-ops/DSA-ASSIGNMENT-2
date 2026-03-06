# Unit 2 – Linear Data Structures


# 7. Arrays 1D – Operations + Shifting Cost Insight
def array_operations():
    arr = [10, 20, 30, 40]

    print("Original Array:", arr)

    # Insert
    arr.insert(2, 25)
    print("After Insertion:", arr)

    # Delete
    arr.remove(30)
    print("After Deletion:", arr)

    # Traverse
    print("Traversal:")
    for i in arr:
        print(i, end=" ")
    print("\nTime Complexity: O(n)")


# 8. Arrays 2D – Matrix Traversal
def matrix_traversal():
    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]

    print("\nMatrix Traversal:")

    for row in matrix:
        for val in row:
            print(val, end=" ")
        print()

    print("Time Complexity: O(rows * cols)")


# 9. Dynamic Array Simulation – Resize + Amortized Append
def dynamic_array():
    arr = []

    print("\nDynamic Array Simulation:")

    for i in range(1, 6):
        arr.append(i)
        print("After append:", arr)

    print("Amortized Append Complexity: O(1)")


# 10. Singly Linked List
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:

    def __init__(self):
        self.head = None

    def insert(self, data):
        new = Node(data)

        if not self.head:
            self.head = new
            return

        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = new

    def traverse(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")

    def delete(self, value):
        temp = self.head

        if temp and temp.data == value:
            self.head = temp.next
            return

        prev = None
        while temp and temp.data != value:
            prev = temp
            temp = temp.next

        if temp:
            prev.next = temp.next


# 11. Doubly Linked List
class DNode:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:

    def __init__(self):
        self.head = None

    def insert_after(self, prev_node, data):
        new = DNode(data)

        new.next = prev_node.next
        prev_node.next = new
        new.prev = prev_node

        if new.next:
            new.next.prev = new

    def traverse(self):
        temp = self.head
        while temp:
            print(temp.data, end=" <-> ")
            temp = temp.next
        print("None")


# 12. Stack via Singly Linked List
class Stack:

    def __init__(self):
        self.stack = []

    def push(self, x):
        self.stack.append(x)

    def pop(self):
        if self.stack:
            return self.stack.pop()

    def is_empty(self):
        return len(self.stack) == 0


def balanced_parentheses(expr):
    stack = Stack()

    pairs = {')': '(', ']': '[', '}': '{'}

    for ch in expr:
        if ch in "([{":
            stack.push(ch)
        elif ch in ")]}":
            if stack.is_empty() or stack.pop() != pairs[ch]:
                return False

    return stack.is_empty()


# 13. Queue via Singly Linked List
class Queue:

    def __init__(self):
        self.queue = []

    def enqueue(self, x):
        self.queue.append(x)

    def dequeue(self):
        if self.queue:
            return self.queue.pop(0)

    def front(self):
        if self.queue:
            return self.queue[0]


# Main Test Section – Run Unit 2 Experiments
if __name__ == "__main__":

    print("=== Unit 2 Assignment Demo ===\n")

    # Array 1D
    print("7. Array 1D Operations")
    array_operations()

    # Matrix traversal
    print("\n8. 2D Array Matrix Traversal")
    matrix_traversal()

    # Dynamic Array
    print("\n9. Dynamic Array")
    dynamic_array()

    # Singly Linked List
    print("\n10. Singly Linked List")
    sll = SinglyLinkedList()
    sll.insert(10)
    sll.insert(20)
    sll.insert(30)

    print("Linked List:")
    sll.traverse()

    sll.delete(20)
    print("After Deletion:")
    sll.traverse()

    # Balanced Parentheses
    print("\n12. Balanced Parentheses Check")
    expr = "{[()]}"
    print(expr, "Balanced:", balanced_parentheses(expr))

    # Queue
    print("\n13. Queue Operations")
    q = Queue()
    q.enqueue(10)
    q.enqueue(20)
    q.enqueue(30)

    print("Front:", q.front())
    print("Dequeued:", q.dequeue())
    print("Front after dequeue:", q.front())

    print("\nAll Unit 2 experiments executed successfully.")
