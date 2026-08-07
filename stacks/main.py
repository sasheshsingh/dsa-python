class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Stack:
    height = 0
    head = None
    def __init__(self, value):
        new_node = Node(value)
        self.head = new_node
        self.height = 1

    def push(self, value):
        new_node = Node(value)
        if self.height == 0:
            self.head = new_node
            self.height = 1
        else:
            new_node.next = self.head
            self.head = new_node
            self.height += 1
        

    def printStack(self):
        cur = self.head
        while cur is not None:
            print(cur.data,end="->" if cur.next else "")
            cur = cur.next
        print()


s1 = Stack(10)
s1.push(20)
s1.push(30)
s1.printStack()