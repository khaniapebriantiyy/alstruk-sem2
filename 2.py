# Stack sederhana dengan fungsi berbahasa Indonesia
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

# Fungsi untuk menentukan prioritas operator
def prioritas(op):
    if op == '+' or op == '-':
        return 1
    elif op == '*' or op == '/':
        return 2
    return 0

# Fungsi untuk mengubah dari infix ke postfix
def ubah_ke_postfix(infix):
    stack = Stack()
    postfix = []
    token = infix.split()

    for t in token:
        if t.isalnum():  # operand (angka/huruf)
            postfix.append(t)
        elif t == '(':
            stack.tambah(t)
        elif t == ')':
            while not stack.kosong() and stack.atas() != '(':
                postfix.append(stack.ambil())
            stack.ambil()  # buang tanda kurung buka
        else:  # operator
            while not stack.kosong() and prioritas(t) <= prioritas(stack.atas()):
                postfix.append(stack.ambil())
            stack.tambah(t)

    while not stack.kosong():
        postfix.append(stack.ambil())

    return ' '.join(postfix)

# Program utama
infix_input = input("Masukkan ekspresi infix (pisahkan tiap token dengan spasi): ")
postfix_output = ubah_ke_postfix(infix_input)
print("Hasil postfix:", postfix_output)
