from Classes.Lists.SinglyLinkedList import SinglyLinkedList


class StackLIFO:

    def __init__(self):
        self._list = SinglyLinkedList()

    def push(self, value):
        self._list.add_at_beginning(value)

    def pop(self):
        return self._list.remove_from_beginning()

    def peek(self):
        return self._list.head.value if self._list.head is not None else None

    def count_elements(self):
        return self._list.count_elements()

    def to_list(self):
        return self._list.to_list()