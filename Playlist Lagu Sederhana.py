class Node:
    def __init__(self, id, title):
        self.id = id
        self.title = title
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    # 1. Tambah di awal
    def add_first(self, id, title):
        new_node = Node(id, title)
        new_node.next = self.head
        self.head = new_node
        print(f"Lagu {title} telah ditambahkan di awal")

    # 2. Tambah di akhir
    def add_last(self, id, title):
        new_node = Node(id, title)

        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node

        print(f"Lagu {title} telah ditambahkan di akhir")

    # 3. Hapus berdasarkan ID
    def delete_by_id(self, id):
        current = self.head
        prev = None

        while current:
            if current.id == id:
                if prev is None:
                    self.head = current.next  # hapus di awal
                else:
                    prev.next = current.next  # hapus di tengah/akhir

                print(f"Lagu {current.title} dengan ID {id} telah dihapus")
                return

            prev = current
            current = current.next

        print("ID tidak ditemukan.")

    # 4. Cari data
    def search(self, id):
        current = self.head
        while current:
            if current.id == id:
                print(f"Ditemukan lagu {current.title}")
                return
            else:
                current = current.next
        print("Data tidak ditemukan")

    # 5. Tampilkan semua
    def display(self):
        if self.head is None:
            print("Playlist masih kosong")
            return

        current = self.head
        print("Playlist:")

        while current:
            print(f"ID: {current.id} | {current.title}")
            current = current.next

    # 6. Hitung jumlah node
    def count(self):
        count = 0
        current = self.head

        while current:
            count += 1
            current = current.next

        print(f"Jumlah lagu dalam playlist : {count}")

def main():
    playlist = SinglyLinkedList()

    while True:
        print("\n------------------- PLAYLIST MENU -------------------")
        print("1. Tambah Lagu")
        print("2. Hapus Lagu berdasarkan ID")
        print("3. Cari Lagu")
        print("4. Tampilkan Playlist")
        print("5. Hitung Jumlah Lagu")
        print("6. Keluar")
        print("----------------------------------------------------")

        pilihan = input("Pilih menu: ")

        if pilihan == '1':
            print("\n-------------------- TAMBAH LAGU -------------------")
            print("1. Tambah di Awal")
            print("2. Tambah di Akhir")
            print("----------------------------------------------------")

            sub_pilihan = input("Pilih metode: ")
            id = int(input("ID Lagu   : "))
            title = input("Judul Lagu : ")

            if sub_pilihan == '1':
                playlist.add_first(id, title)
            elif sub_pilihan == '2':
                playlist.add_last(id, title)
            else:
                print("Pilihan tidak valid.")

        elif pilihan == '2':
            print("\n-------------------- HAPUS LAGU ---------------------")
            id = int(input("Masukkan ID lagu yang ingin dihapus: "))
            print("----------------------------------------------------")
            playlist.delete_by_id(id)

        elif pilihan == '3':
            print("\n--------------------- CARI LAGU ---------------------")
            id = int(input("Masukkan ID lagu yang dicari: "))
            print("----------------------------------------------------")
            playlist.search(id)

        elif pilihan == '4':
            print("\n------------------ DAFTAR PLAYLIST ------------------")
            playlist.display()
            print("----------------------------------------------------")

        elif pilihan == '5':
            print("\n------------------ JUMLAH LAGU ----------------------")
            playlist.count()
            print("----------------------------------------------------")

        elif pilihan == '6':
            print("\nTerima kasih 🎵")
            break

        else:
            print("Pilihan tidak valid.")

if __name__ == "__main__":
    main()