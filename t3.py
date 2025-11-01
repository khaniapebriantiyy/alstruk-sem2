class Stack :
    def __init__(self):
        self.items = []
    
    def push(self, item):
        self.items.append(item)
    
    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        raise IndexError("Stack kosong! tidak bisa peek!")

    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        raise IndexError("Stack kosong! Tidak bisa pop!")
    
    def is_empty(self):
        return len(self.items) == 0
    
def ini_simetris(kristal):
    stack = Stack()

    for karakter in kristal:
        stack.push(karakter)

    for kr in range(len(kristal)//2):
        if kristal[kr] != stack.pop():
            return False
    return True

data = [["A", "B", "C", "B", "A"], ["X", "Y", "Y", "X"], ["A", "B", "C"]]
for case in data:
    if ini_simetris(case):
        print(f'{case} = pola simetri magis')
    else :
        print(f'{case} = bukan pola simetris')
