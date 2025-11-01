class Stack:
    def __init__(self):
        self.stack = []
    
    # Menambahkan elemen ke dalam stack
    def push(self, item):
        self.stack.append(item)
    
    # Menghapus elemen paling atas dari stack
    def pop(self):
        if not self.is_empty():
            return self.stack.pop()
        else:
            return "Stack is empty"
    
    # Melihat elemen paling atas tanpa menghapusnya
    def peek(self):
        if not self.is_empty():
            return self.stack[-1]
        else:
            return "Stack is empty"
    
    # Mengecek apakah stack kosong
    def is_empty(self):
        return len(self.stack) == 0
    
    # Mengecek ukuran stack
    def size(self):
        return len(self.stack)

# Menggunakan Stack
stack = Stack()

# Push beberapa elemen
stack.push(10)
stack.push(20)
stack.push(30)

print("Elemen paling atas:", stack.peek())  # Output: 30
print("Ukuran stack:", stack.size())       # Output: 3

# Pop elemen
print("Elemen yang di pop:", stack.pop())  # Output: 30
print("Ukuran stack setelah pop:", stack.size())  # Output: 2

# Cek apakah stack kosong
print("Apakah stack kosong?", stack.is_empty())  # Output: False

# Pop semua elemen
print("Elemen yang di pop:", stack.pop())  # Output: 20
print("Elemen yang di pop:", stack.pop())  # Output: 10

# Cek apakah stack kosong setelah semua pop
print("Apakah stack kosong?", stack.is_empty())  # Output: True


print("panjang stack adalah", stack.size())

