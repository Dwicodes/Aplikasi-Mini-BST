from bst import BinarySearchTree
from tree_view import print_tree
from tree_graphviz import export_bst_to_png

FILE_PATH = "tree_data.json"
bst = BinarySearchTree()
bst.load_from_file(FILE_PATH)

while True:
    print("\n=== APLIKASI MINI BST ===")
    print("1. Tambah angka")
    print("2. Cari angka")
    print("3. Hapus angka")
    print("4. Tampilkan traversal")
    print("5. Tampilkan bentuk pohon (teks)")
    print("6. Ekspor visualisasi ke PNG")
    print("7. Keluar")
    pilihan = input("Pilih menu: ")

    if pilihan == '1':
        angka = int(input("Masukkan angka: "))
        bst.insert(angka)
        bst.save_to_file(FILE_PATH)
    elif pilihan == '2':
        cari = int(input("Cari angka: "))
        print("Ditemukan!" if bst.search(cari) else "Tidak ditemukan.")
    elif pilihan == '3':
        hapus = int(input("Angka yang akan dihapus: "))
        bst.delete(hapus)
        bst.save_to_file(FILE_PATH)
    elif pilihan == '4':
        print("Inorder  :", bst.inorder())
        print("Preorder :", bst.preorder())
        print("Postorder:", bst.postorder())
    elif pilihan == '5':
        print("\nVisualisasi struktur pohon:")
        print_tree(bst.root)
    elif pilihan == '6':
        export_bst_to_png(bst.root)
    elif pilihan == '7':
        print("Sampai jumpa!")
        break
    else:
        print("Pilihan tidak valid!")
