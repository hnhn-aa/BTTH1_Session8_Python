username = ""
title = ""
video_description = ""
hashtags_list = []

choice = ""
while choice != "5":
    choice = input('''\n
        =======================================================
        |            HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK         |
        =======================================================
        |  1. Nhập và phân tích thông tin video               |
        |  2. Chuẩn hóa tên tài khoản                         |
        |  3. Kiểm tra tính hợp lệ của hashtag                |
        |  4. Tìm kiếm và thay thế từ khóa trong mô tả        |
        |  5. Thoát chương trình                              |
        =======================================================
        => Mời bạn chọn chức năng (1-5): ''').strip()

    match choice:
        case "1":
            raw_username = input("Nhập tên tài khoản người đăng video: ")
            raw_title = input("Nhập tiêu đề video: ")
            raw_description = input("Nhập mô tả video: ")
            raw_hashtags = input("Nhập danh sách hashtag (cách nhau bởi dấu phẩy): ")

            if raw_username.strip() == "":
                print("Tên tài khoản không được rỗng")
                continue

            if raw_description.strip() == "":
                print("Mô tả video không được rỗng")
                continue

            username = raw_username.strip()
            video_description = raw_description.strip()
            
            title = " ".join([word.capitalize() for word in raw_title.strip().split()])
            
            hashtags_list = []
            if raw_hashtags.strip() != "":
                raw_list = raw_hashtags.split(",")
                for h in raw_list:
                    if h.strip() != "":
                        hashtags_list.append(h.strip())

            print(f"\n- Tên tài khoản sau khi loại bỏ khoảng trắng đầu và cuối: {username}")
            print(f"- Tiêu đề sau khi loại bỏ khoảng trắng đầu và cuối, viết hoa chữ cái đầu mỗi từ: {title}")
            print(f"- Mô tả sau khi loại bỏ khoảng trắng đầu và cuối: {video_description}")
            print(f"- Độ dài mô tả video: {len(video_description)}")
            print(f"- Số lượng từ trong mô tả video: {len(video_description.split())}")
            print(f"- Danh sách hashtag sau khi chuẩn hóa khoảng trắng: {hashtags_list}")
            print(f"- Số lượng hashtag: {len(hashtags_list)}")
            print(f"- Mô tả video được chuyển toàn bộ sang chữ thường: {video_description.lower()}")
            print(f"- Mô tả video được chuyển toàn bộ sang chữ hoa: {video_description.upper()}")

        case "2":
            print(f"Tên tài khoản ban đầu: \"{username}\"")
            
            normalized_username = username.lower()
            
            if normalized_username != "" and normalized_username[0] != "@":
                normalized_username = "@" + normalized_username
                
            print(f"Tên tài khoản sau khi được chuẩn hóa: \"{normalized_username}\"")
        case "3":
            hashtag = input("Nhập một hashtag để kiểm tra: ").strip()

            if hashtag == "":
                print("Hashtag không hợp lệ (Không được rỗng)")
                continue

            if hashtag[0] != "#":
                print("Hashtag không hợp lệ (Phải bắt đầu bằng ký tự #)")
                continue

            if " " in hashtag:
                print("Hashtag không hợp lệ (Không được chứa khoảng trắng)")
                continue

            if len(hashtag) < 2:
                print("Hashtag không hợp lệ (Phải có ít nhất 2 ký tự)")
                continue
                
            content_after_hash = hashtag[1:]
            is_valid_chars = True
            for char in content_after_hash:
                if not (char.isalnum() or char == "_"):
                    is_valid_chars = False
                    break
                    
            if is_valid_chars == False:
                print("Hashtag không hợp lệ (Chứa ký tự đặc biệt không được phép)")
                continue

            print("Hashtag hợp lệ")
            
            if hashtag not in hashtags_list:
                hashtags_list.append(hashtag)
        case "4":
            search_word = input("Từ khóa cần tìm: ")
            replace_word = input("Từ khóa thay thế: ")

            if search_word in video_description:
                count_appear = video_description.count(search_word)
                video_description = video_description.replace(search_word, replace_word)
                
                print(f"-> Hiển thị mô tả mới sau khi thay thế: {video_description}")
                print(f"-> Hiển thị số lần từ khóa cần tìm xuất hiện trong mô tả: {count_appear}")
            else:
                print("Không tìm thấy từ khóa cần tìm trong mô tả video.")
        case "5":
            print("Thoát chương trình")
        case _:
            print("Lựa chọn không hợp lệ và yêu cầu nhập lại.")