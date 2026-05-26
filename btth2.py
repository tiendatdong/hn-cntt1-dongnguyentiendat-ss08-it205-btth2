print("+========================================================+")
print("|       HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPPEE       |")
print("+========================================================+")
while True:
    print("1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên shop")
    print("3. Kiểm tra mã giảm giá hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm")
    print("5. Thoát chương trình")
    try:
        choose = int(input("Mời bạn chọn chức năng (1-5): "))
    except ValueError:
        print("Lựa chọn không hợp lệ!")
        continue
    if choose == 1:
        name_shop = input("Nhập tên shop: ")
        name_prd = input("Nhập tên sản phẩm: ")
        des_prd = input("Nhập mô tả sản phẩm: ")
        category = input("Nhập danh mục sản phẩm: ")
        list_find = input("Nhập các từ khóa muốn tìm kiếm: ")
        new_shop = name_shop.strip()
        new_prd = name_prd.strip().title()
        new1_des = des_prd.strip().lower()
        new2_des = des_prd.strip().upper()
        len_des = len(des_prd)
        new_cate = category.strip().lower()
        new_find = list_find.strip().split(";")
        count_find = len(list_find)
        print("THỐNG KÊ THÔNG TIN MUA HÀNG")
        print(f"Tên shop là: {new_shop}")
        print(f"Tên sản phẩm là: {new_prd}")
        print(f"Mô tả sản phẩm viết thường là: {new1_des}")
        print(f"Mô tả sản phẩm viết hoa là: {new2_des}")
        print(f"Độ dài mô tả sản phẩm là: {len_des}")
        print(f"Danh mục sản phẩm là: {new_cate}")
        print(f"Các từ khóa muốn tìm kiếm là: {new_find}")
        print(f"Số lượng từ khóa tìm kiếm là: {count_find}")
    elif choose == 2:
        name_shops = name_shop.strip().lower().split("-")
        out_name = "shop-" + "-".join(name_shops)
        print(f"Tên shop ban đầu là: {name_shop}")
        print(f"Tên shop sau khi chuẩn hóa là: {out_name}")
    elif choose == 3:
        discount = input("Nhập mã giảm giá: ").upper()
        len_discount = len(discount)
        if discount == "":
            print("Mã giảm giá không được rỗng")
        elif discount != discount.strip():
            print("Mã giảm giá không được chứa khoảng trắng")
        elif len_discount < 6 and len_discount > 12:
            print("Mã giảm giá phải có độ dài từ 6 đến 12 ký tự")
        elif not discount.startswith("SALE"):
            print("Mã giảm giá phải bắt đầu bằng chuỗi SALE")
        else:
            print("Mã giảm giá hợp lệ")
    elif choose == 4:
        find_word = input("Nhập từ khóa cần tìm kiếm: ")
        count_find = len(new_find)
        if find_word not in des_prd:
            print("Không tìm thấy từ cần tìm")
        else:
            change_word = input("Nhập từ khóa cần thay thế: ")
            word_after = des_prd.replace(find_word, change_word)
            print(f"Mô tả sau khi thay thế: {word_after}")
    elif choose == 5:
        print("Thoát chương trình.....")
        break

        