from Classes.Node import Node
from Classes.Lists.SinglyLinkedList import SinglyLinkedList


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