class Stack :
    def __init__(self):
        self.items = []
        
    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        raise IndexError("tidak bisa pop")
    
    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        raise IndexError("tidak bisa peek!")
    
    def is_empty(self):
        return len(self.items) == 0
    
def simetris(cristal):
    stack = Stack()
    
    for karakter in cristal:
        stack.push(karakter)
    for k in range(len(cristal)//2):
        if cristal[k] != stack.pop():
            return False
    return True

data = [["A", "B", "C", "B", "A"], ["X", "Y", "Y", "X"], ["A", "B", "C"]]

for kasus in data :
    if simetris(kasus):
        print(f"{kasus} simetris")
    else :
        print(f"{kasus} buka pola simetris")
        
                   