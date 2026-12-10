class Node:
    def __init__(self,value):
        self.value = value
        self.next_node = None
        self.previous_node = None

class SinglyLinkedList:
   def __init__(self):
        self.head: Node | None = None
        self.tail: Node | None = None
        self._size = 0

   def add_at_beginning(self,value):
        new_node = Node(value)
        new_node.next_node = self.head
        if self.head is None:
            self.tail = new_node
        self.head = new_node
        self._size+=1

   def add_at_end(self,value):
       new_node = Node(value)
       if self.head is None:
           self.head = new_node
           self.tail = new_node
       else:
            self.tail.next_node = new_node
            self.tail = new_node
       self._size +=1

   def remove_from_beginning(self):
       if self.head is None:
           return None
       removed_value = self.head.value
       self.head = self.head.next_node
       if self.head is None:
           self.tail = None
       self._size -=1
       return removed_value

   def remove_from_end(self):
       if self.head is None:
           return None
       if self.head.next_node is None:
           removed_value = self.head.value
           self.head = None
           self.tail = None
           self._size -=1
           return removed_value
       current = self.head
       while current.next_node.next_node is not None:
           current = current.next_node
       removed_value = current.next_node.value
       current.next_node = None
       self.tail = current
       self._size -=1
       return removed_value

   def remove_value(self,value):
       if self.head is None:
           return None
       if self.head.value == value:
           return self.remove_from_beginning()
       current = self.head
       while current.next_node is not None:
           if current.next_node.value == value:
               removed_value = current.next_node.value
               if current.next_node == self.tail:
                   self.tail = current.next_node
               current.next_node = current.next_node.next_node
               self._size -=1
               return removed_value
           current = current.next_node
       return None

   def find(self,value):
       if self.head is not None:
           current = self.head
           while current:
               if current.value == value:
                   return current
               current = current.next_node
       return None

   def count_elements(self):
       return self._size

   def to_list(self):
       list = []
       current = self.head
       while current is not None:
           list.append(current.value)
           current = current.next_node
       return list

class DoublyLinkedList(SinglyLinkedList):

    def add_at_beginning(self,value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next_node = self.head
            self.head.previous_node = new_node
            self.head = new_node
        self._size += 1

    def add_at_end(self,value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.previous_node = self.tail
            self.tail.next_node = new_node
            self.tail = new_node
        self._size += 1

    def remove_from_beginning(self):
        if self.head is None:
            return None
        removed_value = self.head.value
        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.head = self.head.next_node
            self.head.previous_node = None
        self._size -=1
        return removed_value

    def remove_from_end(self):
        if self.tail is None:
            return None
        removed_value = self.tail.value
        if self.tail == self.head:
            self.head = None
            self.tail = None
        else:
            self.tail = self.tail.previous_node
            self.tail.next_node = None
        self._size -= 1
        return removed_value

    def remove_value(self,value):
        if self.head is None:
            return None
        if self.head.value == value:
            return self.remove_from_beginning()
        current = self.head.next_node
        while current is not None:
            if current.value == value:
                if current == self.tail:
                    return self.remove_from_end()
                current.previous_node.next_node = current.next_node
                current.next_node.previous_node = current.previous_node
                self._size -= 1
                return current.value
            current = current.next_node
        return None

    def to_list_reverse(self):
        list = []
        current = self.tail
        while current is not None:
            list.append(current.value)
            current = current.previous_node
        return list

class CircularSinglyLinkedList(SinglyLinkedList):
    def add_at_beginning(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            new_node.next_node = new_node
        else:
            new_node.next_node = self.head
            self.head = new_node
            self.tail.next_node = self.head
        self._size += 1

    def add_at_end(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            new_node.next_node = new_node
        else:
            self.tail.next_node = new_node
            self.tail = new_node
            self.tail.next_node = self.head
        self._size += 1

    def remove_from_beginning(self):
        if self.head is None:
            return None
        removed_value = self.head.value
        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.head = self.head.next_node
            self.tail.next_node = self.head
        self._size -= 1
        return removed_value

    def remove_from_end(self):
        if self.head is None:
            return None
        if self.head == self.tail:
            removed_value = self.head.value
            self.head = None
            self.tail = None
            self._size -= 1
            return removed_value

        current = self.head
        while current.next_node != self.tail:
            current = current.next_node
        removed_value = self.tail.value
        current.next_node = self.head
        self.tail = current
        self._size -= 1
        return removed_value

    def remove_value(self, value):
        if self.head is None:
            return None
        if self.head.value == value:
            return self.remove_from_beginning()
        current = self.head
        while current.next_node != self.head:
            if current.next_node.value == value:
                removed_value = current.next_node.value
                if current.next_node == self.tail:
                    self.tail = current
                current.next_node = current.next_node.next_node
                self._size -= 1
                return removed_value
            current = current.next_node
        return None

    def find(self, value):
        if self.head is None:
            return None
        current = self.head
        for _ in range(self._size):
            if current.value == value:
                return current
            current = current.next_node
        return None

    def to_list(self):
        list = []
        if self.head is None:
            return list
        current = self.head
        for _ in range(self._size):
            list.append(current.value)
            current = current.next_node
        return list
class CircularDoublyLinkedList(DoublyLinkedList):

    def add_at_beginning(self,value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            new_node.next_node = new_node
            new_node.previous_node = new_node
        else:
            new_node.next_node = self.head
            new_node.previous_node = self.tail
            self.head.previous_node = new_node
            self.tail.next_node = new_node
            self.head = new_node
        self._size += 1

    def add_at_end(self,value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            new_node.next_node = new_node
            new_node.previous_node = new_node
        else:
            new_node.previous_node = self.tail
            new_node.next_node = self.head
            self.tail.next_node = new_node
            self.head.previous_node = new_node
            self.tail = new_node
        self._size += 1

    def remove_from_beginning(self):
        if self.head is None:
            return None
        removed_value = self.head.value
        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.head = self.head.next_node
            self.head.previous_node = self.tail
            self.tail.next_node = self.head
        self._size -= 1
        return removed_value

    def remove_from_end(self):
        if self.tail is None:
            return None
        removed_value = self.tail.value
        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.tail = self.tail.previous_node
            self.tail.next_node = self.head
            self.head.previous_node = self.tail
        self._size -= 1
        return removed_value

    def remove_value(self,value):
        if self.head is None:
            return None
        if self.head.value == value:
            return self.remove_from_beginning()

        current = self.head.next_node
        while current != self.head:
            if current.value == value:
                if current == self.tail:
                    return self.remove_from_end()
                current.previous_node.next_node = current.next_node
                current.next_node.previous_node = current.previous_node
                self._size -= 1
                return current.value
            current = current.next_node
        return None

    def find(self, value):
        if self.head is None:
            return None
        current = self.head
        for _ in range(self._size):
            if current.value == value:
                return current
            current = current.next_node
        return None
    def to_list(self):
        list = []
        if self.head is None:
            return list
        current = self.head
        for _ in range(self._size):
            list.append(current.value)
            current = current.next_node
        return list
    def to_list_reverse(self):
        list = []
        if self.head is None:
            return list
        current = self.tail
        for _ in range(self._size):
            list.append(current.value)
            current = current.previous_node
        return list
class QueueFIFO(SinglyLinkedList):
    pass
class StackLIFO(SinglyLinkedList):
    pass

lista = CircularDoublyLinkedList()
lista.add_at_beginning(5)
lista.add_at_end(17)
lista.add_at_beginning(3)
print(lista.to_list())
lista.add_at_end(6)
lista.add_at_beginning(7)
print(lista.find(99))
print(lista.to_list())
lista.remove_from_beginning()
lista.remove_from_end()
print(lista.to_list())
lista.add_at_beginning(8)
print(lista.to_list())
