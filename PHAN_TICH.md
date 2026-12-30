# Phân tích và thiết kế bảng thi đua tài xế

## 1. Input và Output

| Hàm | Đầu vào | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| valid drivers | drivers là iterable các tuple mã, tên, số chuyến, điểm | valid và skipped, giữ nguyên thứ tự | Bẫy 3 loại bản ghi lỗi, kiểm tra điểm trước rồi số chuyến, nối thông báo bỏ qua theo thứ tự gốc. Bẫy 5 không sửa drivers |
| rank drivers | drivers và rule dạng chuỗi | Danh sách mã tài xế đã xếp theo quy tắc | Bẫy 1 phá hòa bằng mã tăng dần. Bẫy 2 tên giảm dần, cùng tên mã tăng dần. Bẫy 3 bỏ lỗi. Bẫy 4 chuẩn hóa rule, sai trả một dòng thông báo. Bẫy 5 không sửa đầu vào, 5000 bản ghi chạy nhanh |
| board | drivers, rule và k | Danh sách dòng xếp hạng nối các dòng bỏ qua | Bẫy 1, 2, 3, 5 như trên. Bẫy 4 rule sai trả một dòng thông báo, k không hoặc âm bỏ qua phần xếp hạng, k lớn lấy hết |

## 2. Khóa cho quy tắc thi đua

Dùng một lượt sorted với khóa đổi dấu điểm và số chuyến, giữ mã tăng dần. Phép đổi dấu đảo chiều thứ tự số nên xếp giảm dần được cho điểm và số chuyến, còn mã chuỗi giữ chiều tăng dần để phá hòa.

## 3. Danh bạ bằng hai lượt

Lượt 1 xếp theo mã tăng dần làm khóa phụ. Lượt 2 xếp theo tên giảm dần với chiều đảo ngược, dựa vào tính ổn định của sorted để giữ mã tăng dần khi trùng tên. Không dùng đảo ngược chung cho khóa tên và mã vì sẽ đảo luôn thứ tự mã.

| Lượt | Khóa | Thứ tự sau lượt |
|---|---|---|
| Lượt 1 | Mã tăng dần | TX098, TX117, TX150, TX204, TX221, TX309 |
| Lượt 2 | Tên giảm dần, đảo ngược | TX221, TX150, TX204, TX309, TX117, TX098 |

## 4. Giải thuật board và lưu đồ

Bước 1 chuẩn hóa rule, nếu không hợp lệ thì trả một dòng thông báo. Bước 2 gọi hàm lọc để lấy danh sách hợp lệ và danh sách bỏ qua. Bước 3 xếp danh sách hợp lệ theo thi đua một lượt hoặc danh bạ hai lượt. Bước 4 nếu k lớn hơn không thì tạo k dòng xếp hạng đầu tiên. Bước 5 nối danh sách bỏ qua vào cuối rồi trả về.

Lưu đồ theo luồng: Bắt đầu -> Kiểm tra rule -> Sai thì trả thông báo -> Đúng thì lọc hợp lệ và bỏ qua -> Chọn quy tắc xếp -> Kiểm tra k lớn hơn không -> Nối dòng bỏ qua -> Trả kết quả -> Kết thúc.

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| Xếp thi đua bộ dữ liệu chuẩn | TX098, TX117, TX150, TX204, TX309, TX221 | Đạt sau khi chạy kiểm thử |
| Xếp danh bạ bộ dữ liệu chuẩn | TX221, TX150, TX204, TX309, TX117, TX098 | Đạt sau khi chạy kiểm thử |
| Lọc bản ghi lỗi điểm 5,5 và chuyến âm 2 | 6 hợp lệ, 2 dòng bỏ qua đúng thứ tự | Đạt sau khi chạy kiểm thử |
| Bảng thi đua viết hoa kèm khoảng trắng, k bằng 2 | 2 dòng đầu của TX098 và TX117 | Đạt sau khi chạy kiểm thử |
| Bảng với rule sai, k bằng 0 và k bằng 99 | Thông báo lỗi, chỉ dòng bỏ qua, đủ toàn bộ dòng | Đạt sau khi chạy kiểm thử |
| Không sửa danh sách gốc và 5000 tài xế danh bạ | Danh sách gốc giữ nguyên, chạy dưới 1 giây | Đạt sau khi chạy kiểm thử |

## 6. Độ phức tạp

Xếp thi đua tốn thời gian bậc n log n và bộ nhớ phụ bậc n. Xếp danh bạ tốn thời gian bậc n log n cho hai lượt và bộ nhớ phụ bậc n. Bảng hiển thị tốn thời gian bậc n log n cộng k và bộ nhớ phụ bậc n cộng k.