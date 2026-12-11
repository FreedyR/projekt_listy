from Classes.CircularLists.CircularDoublyLinkedList import CircularDoublyLinkedList
from Classes.Lists.DoublyLinkedList import DoublyLinkedList
from Classes.Lists.SinglyLinkedList import SinglyLinkedList
from Classes.QueueFIFO import QueueFIFO
from Classes.StackLIFO import StackLIFO

if __name__ == "__main__":

    print("SinglyLinkedList")
    sgl = SinglyLinkedList()
    for value in (1,7,8):
        sgl.add_at_beginning(value)
    print(sgl.to_list())

    print("DoublyLinkedList")
    dbl = DoublyLinkedList()
    for value in (23,4,6):
        dbl.add_at_end(value)
    print("Head: ",dbl.to_list(),"Tail: ",dbl.to_list_reverse())

    print("CircularDoublyLinkedList")
    cdb = CircularDoublyLinkedList()
    for value in (23,4,6):
        cdb.add_at_end(value)
    print("Head: ",cdb.to_list(),"Tail: ",cdb.to_list_reverse(), "Find(99): ",cdb.find(99))

    print("FIFO")
    qf = QueueFIFO()
    for value in (300,1,27):
        qf.enqueue(value)
    print("Peek: ",qf.peek(), " Dequeue,",[qf.dequeue() for _ in range(4)])

    print("LIFO")
    sl = StackLIFO()
    for value in (300,1,27):
        sl.push(value)
    print("Pop: ",[sl.pop() for _ in range(4)])