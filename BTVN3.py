"""
Input:
choice_input: Chuỗi lựa chọn menu
new_order: Mã đơn hàng mới, nhập vào ở dùng trong chức năng 2
remove_id: Mã đơn hàng cần xóa ở chức năng 3
Output: Danh sách đơn hàng hiện tại, thông báo thêm thành công, thông báo lỗi nếu không tìm thấy mã cần xóa

Luồng chương trình:
Bước 1: Sử dụng vòng lặp while hiển thị menu. Nhập choice_input, kiểm tra hợp lệ trước khi ép kiểu sang số nguyên choice.
Bước 2: Phân nhánh xử lý bằng match choice
Case 1: Kiểm tra danh sách đơn hàng. Nếu rỗng thì in thông báo trống, ngược lại thì in danh sách theo thứ tự tăng dần.
Case 2: Nhận mã đơn hàng mới new_order. Chuẩn hóa bằng cách loại bỏ khoảng trắng thừa và 
chuyển chữ hoa bằng rồi thêm vào cuối danh sách bằng.
Case 3: Nhận mã đơn hàng cần xóa remove_id. Chuẩn hóa tương tự rồi dùng toán tử in để kiểm tra tồn tại
nếu có thì dùng remove() để xóa, ngược lại báo lỗi Không tìm thấy
Case 4: In thông báo và dùng lệnh break để thoát vòng lặp.
Case _: Báo lỗi trực tiếp nếu người dùng nhập số nằm ngoài khoảng từ 1 đến 4.
"""

order_list = ["GE001", "GE002", "GE003"]

while True:
    print(f"""
===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Thêm đơn hàng mới
3. Xóa đơn hàng theo mã
4. Thoát chương trình
""")
    
    choice_input = input("Nhập lựa chọn của bạn (1-4): ").strip()
    
    if not choice_input.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue
        
    choice = int(choice_input)
    
    match choice:
        case 1:
            if len(order_list) == 0:
                print("Danh sách đơn hàng hiện đang trống.")
            else:
                print("Danh sách đơn hàng hiện tại:")
                for index, order in enumerate(order_list, 1):
                    print(f"{index}. {order}")
                    
        case 2:
            new_order = input("Nhập mã đơn hàng mới: ")
            clean_order = new_order.strip().upper()
            order_list.append(clean_order)
            print(f"Đã thêm đơn hàng {clean_order} thành công.")
            
        case 3:
            remove_id = input("Nhập mã đơn hàng cần xóa: ").strip().upper()
            
            if remove_id in order_list:
                order_list.remove(remove_id)
                print(f"Đã xóa thành công đơn hàng {remove_id}.")
            else:
                print("Không tìm thấy mã đơn hàng cần xóa!")
                
        case 4:
            print("Thoát chương trình.")
            break
            
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")