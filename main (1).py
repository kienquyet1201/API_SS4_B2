'''
1. Phân tích lỗi
    1.1. Endpoint hiện tại có Path Parameter không?
        Endpoint hiện tại là Path Parameter vì có {}
    1.2. Path Parameter trong bài này là gì?
        Path Parameter trong bài này là: {status}
    1.3. Khi gọi /orders/status/pending, biến status nhận giá trị gì?
        status = "pending"
    1.4. Vì sao API hiện tại trả về sai dữ liệu?
        Vì không duyệt qua danh sách và lọc ra các trạng thái đúng yêu cầu
    1.5. Dòng code nào đang khiến API bỏ qua giá trị status?
        return orders
'''

# 2. sửa
from fastapi import FastAPI
app = FastAPI()
orders = [
    {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
]
@app.get("/orders/status/{status}")
def get_orders_by_status(status: str):
    lst = []

    for order in orders:
        if order["status"] == status:
            lst.append(order)

    if len(lst) == 0:
        return {"message": "Không tìm thấy"}
    return lst