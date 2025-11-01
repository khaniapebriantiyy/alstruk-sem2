class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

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
    
def infix_to_postfix(karakter):
    stack = Stack()
    postfix = []
    derajat = {"+": 1, "-": 1, "*": 2, "/": 2, "^": 3}
    
    for i in karakter:
        if i.isalnum():  
            postfix.append(i)
        elif i == '(':
            stack.push(i)
        elif i == ')':
            while not stack.is_empty() and stack.peek() != '(':
                postfix.append(stack.pop())
            stack.pop() 
        else:  
            while (not stack.is_empty() and stack.peek() != '(' and
                   derajat.get(i, 0) <= derajat.get(stack.peek(), 0)):
                postfix.append(stack.pop())
            stack.push(i)

    while not stack.is_empty():
        postfix.append(stack.pop())

    return ''.join(postfix)

print("=== Konversi Infix ke Postfix ===")
infix = input("Masukkan ekspresi infix : ")
postfix = infix_to_postfix(infix)
print(f"Hasil ekspresi postfix: {postfix}")
