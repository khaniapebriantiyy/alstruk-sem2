class Stack :
    def __init__(self):
        self.items = 0 
     
    def push(self, item):
        self.item.append(item)
    
    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        raise IndexError("Stack Kosong! tidak bisa peek")
    
    def pop(self):
        if not self.is_empty():
            return self.pop()
        raise IndexError("Stack Kosong! tidak bisa pop")
    
    def is_empty(self):
        return len(self.items) == 0
    
def isHolySequenceValid(symbols):
    stack = Stack()

    for char in symbols:
        stack.push(symbols)
    for k in range(len(symbols)//2):
        if symbols[k] != stack.pop():
            return False
    return True

data = [["Z", "E", "N", "E", "Z"], ["Q", "U", "R", "A", "N", "A", "R", "U", "Q"], ["M", "A", "N", "T", "R", "A"]]
for kasus in data :
    if isHolySequenceValid(kasus):
        print(f"{kasus}  -> kitab dapat dibuka: simetri ilahi ditemukan")
    else:
        print(f"{kasus}  -> kitab terkunci: simetri gagal")


