class Node:
    def __init__(self, data) -> None:
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def insertAtBegining(self, node):
        if self.head is None:
            self.head = node
            return
        
    def inserAtTheEnd(self, data):
        newNode = Node(data)
        currentNode = self.head
        while(currentNode.next):
            currentNode = currentNode.next
        currentNode.next = newNode
        return

    def printLL(self, currentNode):
        while(currentNode):
            print(currentNode.data)
            currentNode = currentNode.next

llist = LinkedList()
newNode = Node('a')
node2 = Node('b')
node2.next = newNode
llist.insertAtBegining(newNode)
llist.insertAtBegining(node2)
llist.inserAtTheEnd('c')
llist.printLL(node2)
