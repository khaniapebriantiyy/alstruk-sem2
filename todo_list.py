import os

FILENAME = 'todo.txt'

def load_tasks():
    if not os.path.exists(FILENAME):
        return []
    with open(FILENAME, "r") as f:
        return [line.strip() for line in f.readlines()]

def save_tasks(tasks):
    with open(FILENAME, "w") as f:
        for task in tasks:
            f.write(task + "\n")

def show_menu():
    print("\n=== TO-DO LIST ===")
    print("1. Lihat semua tugas")
    print("2. Tambah tugas")
    print("3. Hapus tugas")
    print("4. Keluar")

def main():
    tasks = load_tasks()
    while True:
        show_menu()
        choice = input("Pilih menu (1-4): ")
        if choice == "1":
            if not tasks:
                print("Belum ada tugas.")
            else:
                print("\nDaftar Tugas:")
                for idx, task in enumerate(tasks, 1):
                    print(f"{idx}. {task}")
        elif choice == "2":
            task = input("Masukkan nama tugas: ")
            tasks.append(task)
            save_tasks(tasks)
            print("Tugas ditambahkan.")
        elif choice == "3":
            if not tasks:
                print("Tidak ada tugas untuk dihapus.")
                continue
            for idx, task in enumerate(tasks, 1):
                print(f"{idx}. {task}")
            try:
                num = int(input("Masukkan nomor tugas yang ingin dihapus: "))
                if 1 <= num <= len(tasks):
                    removed = tasks.pop(num - 1)
                    save_tasks(tasks)
                    print(f"Tugas '{removed}' dihapus.")
                else:
                    print("Nomor tidak valid.")
            except ValueError:
                print("Input tidak valid.")
        elif choice == "4":
            print("Sampai jumpa!")
            break
        else:
            print("Pilihan tidak valid.")
if __name__ == "__main__":
    main() 

