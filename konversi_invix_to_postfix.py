class Stack :
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)
        print(self.items)

    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        return None
    
    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        return None
    
    def is_empty(self):
        return len(self.items) == 0
    
def infix_to_postfix (karakter):
    stack = Stack()
    hasil = []
    derajat = {"+":1, "-":1, "*":2, "/":2, "^":3}

    for i in karakter :
        if i.isalnum():
            hasil.append(i)
        elif i == '(':
            stack.push(i)
        elif i == ')':
            while not stack.is_empty() and stack.peek() != '(':
                hasil.append(stack.pop())
            stack.pop()
        elif i in derajat :
            while (not stack.is_empty() and stack.peek() != '(' and derajat.get(stack.peek(), 0) >=derajat[i]):
                hasil.append(stack.pop())
            stack.push(i)
    while not stack.is_empty():
        hasil.append(stack.pop())
    print(hasil)
    return "".join(hasil)

infix = input("Masukkan ekspresi infix : ")
print(infix)
postfix = infix_to_postfix(infix)
print(f"postfix : ", postfix)    