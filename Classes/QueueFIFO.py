from Classes.Lists.SinglyLinkedList import SinglyLinkedList


class QueueFIFO:
    def __init__(self):
        self._list = SinglyLinkedList()

    def enqueue(self, value):
        return self._list.add_at_end(value)

    def dequeue(self):
        return self._list.remove_from_beginning()

    def peek(self):
        return self._list.head.value if self._list.head is not None else None

    def count_elements(self):
        return self._list.count_elements()

    def to_list(self):
        return self._list.to_list()