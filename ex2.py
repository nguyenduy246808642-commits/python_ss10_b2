playlist = []

while True:
    print("\n===== PLAYLIST MANAGEMENT =====")
    print("1. Them bai hat")
    print("2. Xem danh sach phat")
    print("3. Xoa bai hat")
    print("4. Sap xep va Trich xuat")
    print("5. Thoat")

    choice = input("Nhap lua chon: ").strip()

    if not choice.isdigit():
        print("Lua chon khong hop le, vui long nhap so nguyen")
        continue

    choice = int(choice)

    match choice:
        case 1:
            print("\n1. Them vao cuoi danh sach")
            print("2. Chen vao vi tri bat ky")

            sub_choice = input("Nhap lua chon: ").strip()

            if not sub_choice.isdigit():
                print("Lua chon khong hop le, vui long nhap so nguyen")
                continue

            sub_choice = int(sub_choice)

            match sub_choice:
                case 1:
                    song_name = input("Nhap ten bai hat: ").strip()

                    playlist.append(song_name)

                    print("Them bai hat thanh cong")
                    print("So luong bai hat hien tai:", len(playlist))

                case 2:
                    song_name = input("Nhap ten bai hat: ").strip()

                    index = input("Nhap vi tri chen: ").strip()

                    if not index.isdigit():
                        print("Vi tri khong hop le")
                        continue

                    index = int(index)

                    if index < 0 or index > len(playlist):
                        print("Vi tri khong hop le")
                        continue

                    playlist.insert(index, song_name)

                    print("Them bai hat thanh cong")
                    print("So luong bai hat hien tai:", len(playlist))

                case _:
                    print("Lua chon khong hop le")

        case 2:
            if len(playlist) == 0:
                print("Danh sach phat hien dang trong!")
                continue

            print("\n===== DANH SACH PHAT =====")

            for index, song in enumerate(playlist, start=1):
                print(f"{index}. {song}")

        case 3:
            if len(playlist) == 0:
                print("Danh sach phat hien dang trong!")
                continue

            print("\n1. Xoa theo ten bai hat")
            print("2. Xoa theo vi tri")

            sub_choice = input("Nhap lua chon: ").strip()

            if not sub_choice.isdigit():
                print("Lua chon khong hop le, vui long nhap so nguyen")
                continue

            sub_choice = int(sub_choice)

            match sub_choice:
                case 1:
                    song_name = input("Nhap ten bai hat can xoa: ").strip()

                    if song_name in playlist:
                        playlist.remove(song_name)

                        print(f"Da xoa bai hat {song_name} khoi danh sach")
                    else:
                        print("Khong tim thay bai hat trong danh sach phat.")

                case 2:
                    index = input("Nhap vi tri can xoa: ").strip()

                    if not index.isdigit():
                        print("Vi tri khong hop le")
                        continue

                    index = int(index)

                    if index < 0 or index >= len(playlist):
                        print("Vi tri khong hop le")
                        continue

                    removed_song = playlist.pop(index)

                    print(f"Da xoa bai hat {removed_song} khoi danh sach")

                case _:
                    print("Lua chon khong hop le")

        case 4:
            if len(playlist) == 0:
                print("Danh sach phat hien dang trong!")
                continue

            print("\n1. Sap xep A-Z")
            print("2. Nghe thu 3 bai dau")

            sub_choice = input("Nhap lua chon: ").strip()

            if not sub_choice.isdigit():
                print("Lua chon khong hop le, vui long nhap so nguyen")
                continue

            sub_choice = int(sub_choice)

            match sub_choice:
                case 1:
                    playlist.sort()

                    print("Danh sach sau khi sap xep:")

                    for index, song in enumerate(playlist, start=1):
                        print(f"{index}. {song}")

                case 2:
                    print("3 bai hat dau tien:")

                    preview_list = playlist[:3]

                    for index, song in enumerate(preview_list, start=1):
                        print(f"{index}. {song}")

                case _:
                    print("Lua chon khong hop le")

        case 5:
            print("Cam on ban da su dung dich vu. Tam biet!")
            break

        case _:
            print("Lua chon khong hop le")