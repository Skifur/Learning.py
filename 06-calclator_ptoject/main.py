while True:
    print("=== CALCULATOR ===")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("0. Exit")
    print(r"    ^\/UwU\/^")

    choice = input("hoi choice an opwptiuon: ^w^")

    if choice == "0":
        print("Nyaaaaaa~")
        break

    if choice in ("1", "2", "3", "4"):
        a = float(input("first numbwer pls UwU "))
        b = float(input("annnd secowd nambwer tooo pweas :3 "))

        if choice == "1":
            print("reawsawlt! ", a + b)
        elif choice == "2":
            print("reawsawlt! ", a - b)
        elif choice == "3":
            print("reawsawlt! ", a * b)
        elif choice == "4":
            if b != 0:
                print("reawsawlt! ", a / b)
            else:
                print("zewro")
    else:
        print("Unknown optiwon >:3 ")