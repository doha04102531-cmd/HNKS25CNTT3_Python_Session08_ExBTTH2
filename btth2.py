shop_name = ""
product_name = ""
product_description = ""
category = ""
keywords_list = []
vouchers_list = []

while True:
    print("\n===== HỆ THỐNG KIỂM DUYỆT SẢN PHẨM SHOPEE =====")
    print("1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên Shop")
    print("3. Kiểm tra mã giảm giá hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả")
    print("5. Thoát chương trình")
    print("===============================================")
    
    choice = input("Nhập lựa chọn của bạn (1-5): ").strip()
    
    if choice == "1":
        print("\n--- CHỨC NĂNG 1: NHẬP DỮ LIỆU & THỐNG KÊ ---")
        
        raw_shop_name = input("Nhập tên shop: ")
        if not raw_shop_name.strip():
            print("Tên shop không được bỏ trống")
            continue
            
        raw_product_name = input("Nhập tên sản phẩm: ")
        
        raw_description = input("Nhập mô tả sản phẩm: ")
        if not raw_description.strip():
            print("Mô tả sản phẩm không được rỗng")
            continue
            
        raw_category = input("Nhập danh mục sản phẩm: ")
        raw_keywords = input("Nhập danh sách từ khóa tìm kiếm (cách nhau bởi dấu phẩy): ")
        
        shop_name = raw_shop_name.strip()
        product_name = " ".join(raw_product_name.strip().split()).title()
        product_description = raw_description.strip()
        
        category = " ".join(raw_category.strip().split()).lower()
        keywords_list = [" ".join(k.strip().split()) for k in raw_keywords.split(",") if k.strip()]
        
        print("\n--- BÁO CÁO THỐNG KÊ SẢN PHẨM ---")
        print(f"Tên shop: {shop_name}")
        print(f"Tên sản phẩm chuẩn hóa: {product_name}")
        print(f"Mô tả sản phẩm chuẩn hóa: {product_description}")
        print(f"Độ dài mô tả sản phẩm: {len(product_description)}")
        print(f"Danh mục sản phẩm: {category}")
        print(f"Danh sách từ khóa: {', '.join(keywords_list)}")
        print(f"Số lượng từ khóa tìm kiếm: {len(keywords_list)}")
        print(f"Mô tả chữ thường: {product_description.lower()}")
        print(f"Mô tả chữ hoa: {product_description.upper()}")
        
    elif choice == "2":
        print("\n--- CHỨC NĂNG 2: CHUẨN HÓA TÊN SHOP ---")
        if not shop_name:
            print("[THÔNG BÁO] Vui lòng chạy Chức năng 1 để nhập dữ liệu trước!")
            continue
            
        words = shop_name.lower().split()
        joined_name = "-".join(words)
        
        if joined_name.startswith("shop-"):
            normalized_shop = joined_name
        else:
            normalized_shop = f"shop-{joined_name}"
            
        print(f"Tên shop ban đầu: \"{shop_name}\"")
        print(f"Tên shop sau khi được chuẩn hóa: \"{normalized_shop}\"")
        
    elif choice == "3":
        print("\n--- CHỨC NĂNG 3: KIỂM TRA MÃ GIẢM GIÁ ---")
        if not shop_name:
            print("[THÔNG BÁO] Vui lòng chạy Chức năng 1 để nhập dữ liệu trước!")
            continue
            
        voucher = input("Nhập mã giảm giá: ")
        
        if not voucher:
            print("Lý do không hợp lệ: Mã giảm giá không được rỗng")
        elif " " in voucher:
            print("Lý do không hợp lệ: Mã giảm giá không được chứa khoảng trắng")
        elif not (6 <= len(voucher) <= 12):
            print("Lý do không hợp lệ: Mã giảm giá phải có độ dài từ 6 đến 12 ký tự")
        elif not voucher.isupper():
            print("Lý do không hợp lệ: Mã giảm giá phải được viết hoa toàn bộ")
        elif not voucher.isalnum():
            print("Lý do không hợp lệ: Mã giảm giá chỉ được chứa chữ cái và chữ số")
        elif not voucher.startswith("SALE"):
            print("Lý do không hợp lệ: Mã giảm giá phải bắt đầu bằng chuỗi SALE")
        else:
            print("Mã giảm giá hợp lệ")
            vouchers_list.append(voucher)
            print(f"Danh sách mã giảm giá hiện tại: {', '.join(vouchers_list)}")
            
    elif choice == "4":
        print("\n--- CHỨC NĂNG 4: TÌM KIẾM VÀ THAY THẾ TỪ KHÓA ---")
        if not product_description:
            print("[THÔNG BÁO] Vui lòng chạy Chức năng 1 để nhập dữ liệu trước!")
            continue
            
        search_keyword = input("Từ khóa cần tìm: ")
        replace_keyword = input("Từ khóa thay thế: ")
        
        if search_keyword in product_description:
            appearances = product_description.count(search_keyword)
            product_description = product_description.replace(search_keyword, replace_keyword)
            print(f"Số lần xuất hiện của từ khóa: {appearances}")
            print(f"Mô tả sau khi thay thế:\n{product_description}")
        else:
            print(f"Từ khóa '{search_keyword}' không tồn tại trong mô tả sản phẩm.")
            
    elif choice == "5":
        print("\nThoát chương trình")
        break
        
    else:
        print("\nLựa chọn không hợp lệ, vui lòng nhập lại!")