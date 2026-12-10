from Classes.Node import Node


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
                   self.tail = current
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