class Stack:
    def __init__(self):
        self.data = []

    def tambah(self, nilai):
        self.data.append(nilai)

    def ambil(self):
        return self.data.pop()

    def kosong(self):
        return len(self.data) == 0

    def atas(self):
        return self.data[-1]
    
def prioritas(op):
    if op == '+' or op == '-':
        return 1
    elif op == '*' or op == '/':
        return 2
    elif op == '^':
        return 3
    return 0

def ubah_ke_postfix(infix):
    stack = Stack()
    postfix = []

    for t in infix:
        if t.isalnum():  
            postfix.append(t)
        elif t == '(':
            stack.tambah(t)
        elif t == ')':
            while not stack.kosong() and stack.atas() != '(':
                postfix.append(stack.ambil())
            stack.ambil()  
        else:  
            while not stack.kosong() and prioritas(t) <= prioritas(stack.atas()):
                postfix.append(stack.ambil())
            stack.tambah(t)

    while not stack.kosong():
        postfix.append(stack.ambil())

    return ''.join(postfix) 


print("=== Konversi Infix ke Postfix ===")
ekspresi_infix = input("Masukkan ekspresi infix : ")
ekspresi_postfix = ubah_ke_postfix(ekspresi_infix)
print("Hasil ekspresi postfix:", ekspresi_postfix)
