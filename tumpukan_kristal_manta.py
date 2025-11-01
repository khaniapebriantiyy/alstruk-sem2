class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)
    
    def peek(self):
        if not self.isEmpty():
            return self.items[-1]
        return None

    def pop(self):
        if not self.isEmpty():
            return self.items.pop()
        return None

    def isEmpty(self):
        return len(self.items) == 0

def isSymmetricCrystal(crystals):
    stack = Stack()

    for karakter in crystals:
        stack.push(karakter)
    for k in range(len(crystals)//2):
        if crystals[k] != stack.pop():
            return False
    return True
 
data = [["A", "B", "C", "B", "A"], ["X", "Y", "Y", "X"], ["A", "B", "C"]]

for case in data:
    if isSymmetricCrystal(case):
        print(f'{case} = pola simetri magis')
    else:
        print(f'{case} = bukan pola simetris')

