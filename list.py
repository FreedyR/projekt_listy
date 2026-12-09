class Node:
    def __init__(self,value):
        self.value = value
        self.next = None
        self.prev = None

class SinglyLinkedList:
   def __init__(self):
        self.head: Node | None = None
        self.tail: Node | None = None
        self._size = 0

   def add_at_beginning(self,value):
        new_node = Node(value)
        new_node.next = self.head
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
            self.tail.next = new_node
            self.tail = new_node
       self._size +=1

   def remove_from_beginning(self):
       if self.head is None:
           return None
       removed_value = self.head.value
       self.head = self.head.next
       if self.head is None:
           self.tail = None
       self._size -=1
       return removed_value

   def remove_from_end(self):
       if self.head is None:
           return None
       if self.head.next is None:
           removed_value = self.head.value
           self.head = None
           self.tail = None
           self._size -=1
           return removed_value
       current = self.head
       while current.next.next is not None:
           current = current.next
       removed_value = current.next.value
       current.next = None
       self.tail = current
       self._size -=1
       return removed_value

   def remove_value(self,value):
       if self.head is None:
           return None
       if self.head.value == value:
           return self.remove_from_beginning()
       current = self.head
       while current.next is not None:
           if current.next.value == value:
               removed_value = current.next.value
               if current.next == self.tail:
                   self.tail = current.next
               current.next = current.next.next
               self._size -=1
               return removed_value
           current = current.next
       return None

   def find(self,value):
       if self.head is not None:
           current = self.head
           while current:
               if current.value == value:
                   return current
               current = current.next
       return None

   def count_elements(self):
       return self._size

   def to_list(self):
       list = []
       current = self.head
       while current is not None:
           list.append(current.value)
           current = current.next
       return list

class DoublyLinkedList(SinglyLinkedList):

    def add_at_beginning(self,value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
        self._size += 1

    def add_at_end(self,value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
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
            self.head = self.head.next
            self.head.prev = None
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
            self.tail = self.tail.prev
            self.tail.next = None
        self._size -= 1
        return removed_value

    def remove_value(self,value):
        if self.head is None:
            return None
        if self.head.value == value:
            return self.remove_from_beginning()
        current = self.head.next
        while current is not None:
            if current.value == value:
                if current == self.tail:
                    return self.remove_from_end()
                current.prev.next = current.next
                current.next.prev = current.prev
                self._size -= 1
                return current.value
            current = current.next
        return None

    def to_list_reverse(self):
        list = []
        current = self.tail
        while current is not None:
            list.append(current.value)
            current = current.prev
        return list

class CircularSinglyLinkedList(SinglyLinkedList):
    def add_at_beginning(self,value):
        pass
    def add_at_end(self,value):
        pass
    def remove_from_beginning(self):
        pass
    def remove_from_end(self):
        pass
    def remove_value(self,value):
        pass
    def find(self,value):
        pass
    def to_list(self):
        pass
class CircularDoublyLinkedList(DoublyLinkedList):
    def add_at_beginning(self,value):
        pass
    def add_at_end(self,value):
        pass
    def remove_from_beginning(self):
        pass
    def remove_from_end(self):
        pass
    def remove_value(self,value):
        pass
    def to_list_reverse(self):
        pass
class QueueFIFO(SinglyLinkedList):
    pass
class StackLIFO(SinglyLinkedList):
    pass
lista = DoublyLinkedList()
lista.add_at_beginning(5)
lista.add_at_end(6)
lista.add_at_beginning(7)
print(lista.to_list())
lista.remove_from_beginning()
lista.remove_from_end()
print(lista.to_list())
lista.add_at_beginning(8)
print(lista.to_list())
print(lista.to_list_reverse())