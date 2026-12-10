from Classes.Node import Node
from Classes.Lists.SinglyLinkedList import SinglyLinkedList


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