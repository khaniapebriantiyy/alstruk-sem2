class Node :
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList :
    def __init__(self):
        self.head = None

    def inset_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
    
    def search(self, key):
        current = self.head
        while current:
            if current.data == key :
                return True
            current = current.next
        return False
    
    def delete(self, key):
        current = self.head
        prev = None
        while current:
            if current.data == key :
                if prev :
                    prev.next = current.next
                else:
                    self.head = current.next
                return True
            prev = current
            current = current.next
        return False 
    
    def display(self):
        current = self.head
        while current :
            print(current.data, end=" -> ")
            current = current.next
        print("None")

d = LinkedList()
d.inset_at_beginning("khania")
d.inset_at_beginning("adam")
d.inset_at_beginning("mars")

d.display()

nama = "abun"
if d.search(nama):
    print(f"{nama} ditemukan di list")
else :
    print (f"{nama} tidak ditemukan di list")

d.delete("adam")
d.display()
