"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục glowhair: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue



def test_roi_khach_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("KH01")
    q.enqueue("KH02")
    q.enqueue("KH03")

    # Khách cuối hàng ("KH03") rời đi
    ket_qua = q.roi_hang("KH03")
 
 
    assert ket_qua is True
    assert q.to_list() == ["KH01", "KH02"]
    assert q.size() == 2
    assert q.tail.value == "KH02"  # Đảm bảo tail đã cập nhật về node kế cuối

    # Thử thêm khách mới để chắc chắn con trỏ tail mới hoạt động bình thường
    q.enqueue("KH04")
    assert q.to_list() == ["KH01", "KH02", "KH04"]


def test_roi_khach_dau_hang():
    q = LinkedQueue()
    q.enqueue("KH01")
    q.enqueue("KH02")
    q.enqueue("KH03")

    # Khách đầu hàng ("KH01") rời đi
    ket_qua = q.roi_hang("KH01")

    assert ket_qua is True
    assert q.to_list() == ["KH02", "KH03"]
    assert q.size() == 2
    assert q.peek() == "KH02"  # Đảm bảo head đã dời sang khách tiếp theo

    # Thử gọi khách vào cắt tóc (dequeue) để chắc chắn head mới hoạt động đúng
    assert q.dequeue() == "KH02"
    assert q.size() == 1