class Stack :
    def __init__(self):
        self.items = []
    
    def push(self, item):
        self.items.append(item) #tambahkan item ke stack 

    def pop(self):
        if not self.is_empty():
            return self.items.pop() #hapus dan kembalikan item teratas 
        raise IndexError("Stack Kosong! Tidak bisa pop")
    
    def peek(self):
        if not self.is_empty():
            return self.items[-1] #lihat item teratas 
        raise IndexError("Stack kosong! Tidak bisa peek")
    
    def is_empty(self):
        return len(self.items) == 0 #cek apakah stack kosong ?
    
    def size(self):
        return len(self.items)
    
    def display(self):
        if not self.is_empty():
            return self.items #lihat item teratas 
        raise IndexError("Stack kosong! Tidak bisa peek")
        
s = Stack()
print ("Menambahkan elemen ke dalam stack")
s.push (10)
s.push (20)
s.push (30)

print(s.is_empty()) #mengecek apakah stack kosong

print("elemen teratas", s.peek())

print("semua elemen stack", s.display())


##mengembalikan huruf 
def reverse_string(teks):
    stack = Stack()
    for karakter in teks :
        stack.push(karakter)
    hasil = ""
    while not stack.is_empty():
        hasil += stack.pop()
    return hasil
print (reverse_string("ubah"))

