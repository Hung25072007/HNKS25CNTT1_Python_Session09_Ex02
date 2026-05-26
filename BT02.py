""" 
    Phân tích lỗi
    Sau khi chạy: insert(0, value) chèn phần tử vào đầu danh sách.
    Sau khi insert, "GE101" nằm ở index 1. Trong khi "GE102-WRONG" đã chuyển sang index 2.
    Sau khi cập nhật danh sách, index 3 không còn đúng như ban đầu.
 """

express_orders = ["GE101","GE102-WRONG","GE103-CANCEL"]

express_orders.append("GE104")

express_orders.insert(0, "GE100-FAST")

express_orders[2] = "GE102-UPDATED"

express_orders.remove("GE103-CANCEL")

current_order = express_orders.pop(0)

print("Danh sách đơn hàng còn lại:",express_orders)

print("Đơn hàng đang giao:",current_order)