# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 05
- **Họ tên:** Nguyễn Trọng Nhân 
- **Lớp:**CNTT06
- **Link repository:**https://github.com/IT301A-KS25-NguyenTrongNhan-CNTT05/NguyenTrongNhan-HCM-CTDL-CNTT06-HD05
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):**Gemini
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:**https://share.gemini.google/tpVqqVcNum5R

## 4.6. Khách rời hàng chờ

> Chấm trực tiếp trên file glowhair/hang_doi.py (phương thức roi_hang).
 
 
- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file glowhair/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py: ..                                                                                                                                                                                                                                   [100%]
2 passed in 0.03s
   


## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

TH1. Hàng rỗng, gọi roi_hang("KH-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có KH-111, khách đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng KH-111, KH-222, KH-333; khách cuối rời hàng, sau đó thêm KH-444
   roi_hang trả True; to_list() = ['KH-111', 'KH-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm KH-444: to_list() = ['KH-111', 'KH-222', 'KH-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng KH-111, KH-222; gọi roi_hang("KH-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['KH-111', 'KH-222']; size() = 2; head is None: False; tail is None: False



| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng |Đúng | |
| TH2. Hàng chỉ có 1 khách, khách đó rời hàng |Đúng | |
| TH3. Khách cuối rời hàng, sau đó thêm 1 khách mới |Đúng | |
| TH4. Mã khách không có trong hàng |Đúng | |


### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value |O(n) |Phải duyệt tuần tự từ head đến hết hàng đợi trong trường hợp node cần tìm nằm ở cuối hoặc không tồn tại. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1) |Chỉ cần thực hiện một số lượng cố định các phép gán lại con trỏ (prev.next, head, tail) và giảm _size. |


Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không giảm, độ phức tạp tổng thể vẫn là $O(n)$ vì danh sách liên kết đôi chỉ giúp truy cập node đứng trước trong $O(1)$ sau khi đã có node hiện tại, còn bước tìm kiếm tuần tự node mang giá trị value từ đầu hàng vẫn tốn $O(n)$.
