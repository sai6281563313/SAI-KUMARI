def insertAtEnd(self,value):
        newNode=Node(value)

        if self.head is None:  
            self.head = newNode
            self.tail = newNode
        else:
            self.tail.next = newNode
            self.tail = newNode
        