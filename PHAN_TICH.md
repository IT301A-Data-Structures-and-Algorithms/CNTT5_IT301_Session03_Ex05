Phân tích lỗi và cách sửa:

1. Liệt kê tay mọi cách đi của bản đồ 2, 3, 4 ô. route_count(0) và route_count(1) phải bằng bao nhiêu? Trường hợp cơ sở `return cells` sai ở đâu?
=>
    * Liệt kê tay (mỗi cách đi là một dãy lượt, tổng các lượt đúng bằng số ô):
        + Bản đồ 2 ô: 1-1, 2 -> 2 cách.
        + Bản đồ 3 ô: 1-1-1, 1-2, 2-1 -> 3 cách.
        + Bản đồ 4 ô: 1-1-1-1, 1-1-2, 1-2-1, 2-1-1, 2-2 -> 5 cách.
    * Chia theo lượt đầu tiên (đúng như công thức đệ quy):
        + Bản đồ 4 ô: lượt đầu 1 -> còn 3 ô (1-1-1, 1-2, 2-1 = 3 cách); lượt đầu 2 -> còn 2 ô (1-1, 2 = 2 cách). Tổng 3 + 2 = 5, khớp liệt kê tay.
        + Bản đồ 3 ô: lượt đầu 1 -> còn 2 ô (2 cách); lượt đầu 2 -> còn 1 ô (1 cách). Tổng 2 + 1 = 3.
        + Bản đồ 2 ô: lượt đầu 1 -> còn 1 ô; lượt đầu 2 -> còn 0 ô. Đếm tay được 2 cách (1-1 và 2), mỗi nhánh đóng góp đúng 1 cách.
    * Từ đó suy ra hai giá trị cơ sở:
        + route_count(1) = 1: bản đồ 1 ô chỉ có một cách là đi lượt "1" (lượt "2" vượt quá đích).
        + route_count(0) = 1: nhánh "tiến 2 ô" của bản đồ 2 ô kết thúc ngay ở đích và phải được tính là 1 cách (cách "không đi thêm lượt nào"). Nếu route_count(0) = 0 thì cách đi "2" bị mất.
        + cells âm = 0 cách: đi quá đích, không phải cách đi hợp lệ.
    * `return cells` sai ở đâu:
        + cells = 1 -> trả 1: đúng (trùng hợp vì 1 = 1).
        + cells = 0 -> trả 0: SAI, cần 1. Mọi nhánh chạm tới 0 ô bị đếm là 0, nên mất toàn bộ các cách đi kết thúc bằng lượt "2".
        + cells âm (ví dụ -3) -> trả -3: SAI, cần 0. Số cách đi không thể âm.
        + Hậu quả: mã cũ tính ra dãy 0, 1, 1, 2, 3, 5, 8, ... (Fibonacci F(n)) thay vì 1, 1, 2, 3, 5, 8, ... (F(n + 1)), tức lệch đi đúng một bậc:
    | cells | Mã cũ trả về | Đúng | Ghi chú |
    |---|---|---|---|
    | 0 | 0 | 1 | sai base case |
    | 1 | 1 | 1 | đúng (trùng hợp) |
    | 2 | 1 | 2 | = route_count đúng của 1 ô |
    | 5 | 5 | 8 | = route_count đúng của 4 ô |
    | 10 | 55 | 89 | = route_count đúng của 9 ô |
    | 40 | 102334155 | 165580141 | đo được sau 21,68 giây chờ |
--------------------------------------------------------------
2. Ba câu hỏi kiểm tra cho route_count của mã hiện tại. Với cells âm thì hàm trả về gì?
=>
    * Câu hỏi (1) - Trường hợp cơ sở trả đúng chưa? -> CHƯA ĐÚNG.
        + `if cells <= 1: return cells` gộp ba trường hợp khác nhau (âm, 0, 1) vào một lệnh trả về chính cells.
        + Chỉ đúng với cells = 1. Sai với cells = 0 (trả 0, cần 1) và cells âm (trả số âm, cần 0).
    * Câu hỏi (2) - Phần ghép từ bài toán nhỏ ra bài toán lớn đúng chưa? -> ĐÚNG.
        + `route_count(cells - 1) + route_count(cells - 2)`: chia mọi cách đi theo lượt đầu tiên là 1 hay 2.
        + Hai nhóm không trùng nhau (lượt đầu khác nhau) và phủ hết mọi cách đi (lượt đầu chỉ có thể là 1 hoặc 2) nên cộng lại là đủ, không thừa không thiếu.
        + Phần ghép đúng nhưng nhận vào kết quả sai từ base case, nên sai lan lên mọi bản đồ từ 2 ô trở lên.
    * Câu hỏi (3) - Mỗi lần gọi có tiến về trường hợp cơ sở không? -> CÓ.
        + Mỗi lần gọi cells giảm 1 hoặc 2, nên sau hữu hạn bước luôn chạm cells <= 1 và dừng.
        + Với cells >= 2, lời gọi nhỏ nhất là cells - 2 >= 0, nên mã cũ không bao giờ tự gọi xuống số âm.
        + Hàm luôn dừng (không đệ quy vô hạn), nhưng số lời gọi tăng theo hàm mũ (xem câu 3, 4): "dừng được" chưa có nghĩa là "dừng kịp".
    * cells âm:
        + Âm thì cells <= 1 đúng nên trả ngay `cells`: route_count(-1) = -1, route_count(-3) = -3 (đã chạy thử trên máy).
        + Kết quả âm là vô nghĩa với "số cách đi"; hệ thống chia quà theo con số này có thể chia ra số phần quà âm. Đúng phải là 0.
--------------------------------------------------------------
3. Cây lời gọi của route_count(5). route_count(3) và route_count(2) xuất hiện bao nhiêu lần?
=>
    * Cây lời gọi (mã cũ; viết tắt rc = route_count, mỗi nút gọi rc(n - 1) bên trái rồi rc(n - 2) bên phải):
```
rc(5)
├── rc(4)
│   ├── rc(3)
│   │   ├── rc(2)
│   │   │   ├── rc(1)   -> 1
│   │   │   └── rc(0)   -> 0  (sai, cần 1)
│   │   └── rc(1)       -> 1
│   └── rc(2)
│       ├── rc(1)       -> 1
│       └── rc(0)       -> 0  (sai, cần 1)
└── rc(3)                     <- tính LẠI y hệt nhánh rc(3) bên trái
    ├── rc(2)
    │   ├── rc(1)       -> 1
    │   └── rc(0)       -> 0  (sai, cần 1)
    └── rc(1)           -> 1
```
    * Số lần mỗi lời gọi xuất hiện:
    | Lời gọi | Số lần | Ghi chú |
    |---|---|---|
    | rc(5) | 1 | lời gọi gốc |
    | rc(4) | 1 | |
    | rc(3) | 2 | 1 lần trong rc(4), 1 lần trực tiếp từ rc(5) |
    | rc(2) | 3 | 1 lần trong mỗi rc(3) (2 lần) + 1 lần trong rc(4) |
    | rc(1) | 5 | lá |
    | rc(0) | 3 | lá |
    | Tổng | 15 | |
        + route_count(3) xuất hiện 2 lần, route_count(2) xuất hiện 3 lần.
        + Số lần xuất hiện của rc(5), rc(4), rc(3), rc(2), rc(1) là 1, 1, 2, 3, 5: chính là dãy Fibonacci. Hai bài toán con rc(n - 1) và rc(n - 2) chồng lấn nhau (rc(n - 1) lại gọi rc(n - 2)) nên cùng một bài toán con bị tính đi tính lại.
        + Chỉ có 6 bài toán khác nhau (rc(0) .. rc(5)) nhưng phải gọi 15 lần: 9 lần là tính lại việc đã làm.
--------------------------------------------------------------
4. Biến đếm toàn cục đo số lời gọi với n = 10, 20, 25. Vì sao bản đồ 40 ô làm màn hình đứng yên?
=>
    * Cách đo: thêm biến toàn cục `calls`, tăng 1 ở đầu hàm, đặt lại 0 trước mỗi lần đo.
```python
import time

calls = 0

def route_count(cells):
    global calls
    calls += 1
    if cells <= 1:
        return cells
    return route_count(cells - 1) + route_count(cells - 2)

for n in (10, 20, 25, 30, 35, 40):
    calls = 0
    start = time.perf_counter()
    result = route_count(n)
    seconds = time.perf_counter() - start
    print(n, result, calls, f"{seconds:.4f} s")
```
    * Số đo trên máy em (Python 3.14.7, Windows 11):
    | n | Số lời gọi | route_count(n) mã cũ | Thời gian | Tỉ lệ số lời gọi so với dòng trên |
    |---|---|---|---|---|
    | 10 | 177 | 55 | 0,01 ms | |
    | 20 | 21.891 | 6.765 | 1,01 ms | x123,7 (tăng n thêm 10) |
    | 25 | 242.785 | 75.025 | 11,73 ms | x11,1 (tăng n thêm 5) |
    | 30 | 2.692.537 | 832.040 | 131,47 ms | x11,1 |
    | 35 | 29.860.703 | 9.227.465 | 1,46 s | x11,1 |
    | 40 | 331.160.281 | 102.334.155 | 21,68 s | x11,1 |
        + Đề chỉ yêu cầu n = 10, 20, 25; em đo thêm 30, 35, 40 để thấy rõ xu hướng.
        + Công thức số lời gọi: C(0) = C(1) = 1, C(n) = 1 + C(n - 1) + C(n - 2) -> C(n) = 2·F(n + 1) - 1 (F là Fibonacci, F(1) = F(2) = 1). Kiểm tra: n = 10 -> 2·89 - 1 = 177, khớp số đo.
        + n tăng 1 thì số lời gọi nhân khoảng 1,618 lần (tỉ lệ vàng φ); n tăng 5 thì nhân khoảng φ⁵ ≈ 11,1 lần, khớp đúng bảng. Đây là tăng theo hàm mũ, cỡ O(φⁿ) ⊂ O(2ⁿ).
        + Chỉ sửa base case (không ghi nhớ) thì kết quả đúng nhưng số lời gọi Y HỆT bảng trên (em đã đo: 177, 21.891, 242.785) -> sửa base case không chữa được việc đứng yên.
    * Vì sao bản đồ 40 ô làm màn hình đứng yên:
        + 40 ô cần 331.160.281 lời gọi; máy em chạy khoảng 15 triệu lời gọi/giây -> đo được 21,68 giây chỉ cho MỘT người chơi. Trong lúc đó chương trình không in gì nên trông như "đứng yên".
        + Ngày khai mạc có hàng trăm nghìn người chơi cùng lúc: mỗi người mở bản đồ là một lần tính lại từ đầu, máy chủ bị chiếm hết CPU.
        + Bản đồ 80 ô: C(80) = 2·37.889.062.373.143.906 - 1 ≈ 7,58 × 10¹⁶ lời gọi -> với 15 triệu lời gọi/giây cần ≈ 5 × 10⁹ giây ≈ 157 năm. Vì vậy "không bao giờ mở được".
        + Gốc rễ: mỗi lời gọi tách thành 2 lời gọi chồng lấn, cùng một route_count(k) bị tính lại hàng triệu lần (ví dụ trong route_count(40), riêng route_count(2) bị tính 63.245.986 lần), trong khi thật ra chỉ có 41 bài toán khác nhau.
--------------------------------------------------------------
5. Cách cải thiện đã chọn. Sau khi sửa, route_count(80) cần bao nhiêu lần tính thật sự? Big-O thời gian.
=>
    * Em chọn: ghi nhớ kết quả bằng `@lru_cache(maxsize=None)` (từ `functools`), đồng thời sửa base case.
```python
from functools import lru_cache

@lru_cache(maxsize=None)
def route_count(cells):
    if cells < 0:
        return 0
    if cells <= 1:
        return 1
    return route_count(cells - 1) + route_count(cells - 2)
```
    * Lý do chọn ghi nhớ thay vì vòng lặp:
        + Giữ nguyên cấu trúc đệ quy, đúng ý tưởng "lượt đầu 1 ô hoặc 2 ô" của đề; không đổi tên hàm, tham số.
        + Cache dùng chung cho mọi lượt gọi: sau lần đầu, hàng trăm nghìn người chơi mở cùng bản đồ chỉ còn là một lần tra cache O(1), màn hình hiện ngay.
    * Cách hoạt động:
        + Lần đầu gặp route_count(k): tính thật rồi lưu kết quả theo khóa k.
        + Lần sau gặp lại route_count(k): trả ngay giá trị đã lưu, KHÔNG gọi xuống tiếp -> cây lời gọi bị "cắt" thành một đường thẳng.
    * Số lần tính thật sự của route_count(80) (đo bằng biến đếm đặt trong thân hàm và `route_count.cache_info()`):
        + 81 lần tính thật (misses = 81): mỗi giá trị cells = 0, 1, 2, ..., 80 đúng một lần. Không có lời gọi số âm vì cells <= 1 đã dừng trước.
        + 78 lần lấy từ cache (hits = 78): mỗi route_count(k) với k = 2..79 được dùng lại một lần khi nút cha cần route_count(k) ở nhánh "tiến 2 ô".
        + Tổng 159 lời gọi, thay vì ≈ 7,58 × 10¹⁶ lời gọi của mã cũ.
        + Thời gian đo được: khoảng 0,13 ms cho route_count(80) lần đầu (yêu cầu < 2 giây).
    * Big-O:
    | Cách | Thời gian | Bộ nhớ phụ | route_count(80) |
    |---|---|---|---|
    | Đệ quy thường (mã cũ) | O(φⁿ) ≈ O(2ⁿ) | O(n): độ sâu đệ quy | ≈ 7,58 × 10¹⁶ lời gọi, ≈ 157 năm |
    | Đệ quy + @lru_cache (bản sửa) | O(n) lần đầu, O(1) các lần sau | O(n): cache n + 1 giá trị và độ sâu đệ quy n | 81 lần tính thật, ≈ 0,13 ms |
    | Vòng lặp từ nhỏ lên (cách thay thế) | O(n) | O(1): chỉ giữ 2 giá trị trước | 79 vòng lặp |
        + Lưu ý: Python giới hạn độ sâu đệ quy khoảng 1.000, nên nếu sau này có bản đồ vài nghìn ô mà gọi thẳng lần đầu thì bản đệ quy sẽ lỗi RecursionError; khi đó nên đổi sang vòng lặp. Bản đồ tối đa hiện tại là 80 ô nên an toàn.
        + Phép cộng số lớn: kết quả 80 ô có 17 chữ số; Python int không tràn số nên không cần xử lý thêm.
--------------------------------------------------------------
6. Ba bộ dữ liệu thử kèm kết quả mong đợi: bản đồ 0 ô, bản đồ 4 ô, số ô âm.
=>
    | Bộ thử | Đầu vào | Kết quả mong đợi | Lý do | Mã cũ trả về | Bản sửa trả về |
    |---|---|---|---|---|---|
    | 1 - Bản đồ 0 ô | route_count(0) | 1 | đã ở đích, đúng 1 cách (không đi lượt nào) | 0 (sai) | 1 (đúng) |
    | 2 - Bản đồ 4 ô | route_count(4) | 5 | 1-1-1-1, 1-1-2, 1-2-1, 2-1-1, 2-2 | 3 (sai) | 5 (đúng) |
    | 3 - Số ô âm | route_count(-3) | 0 | số ô âm không có ý nghĩa | -3 (sai) | 0 (đúng) |
    * Bộ thử thêm trong kiem_tra.py:
        + route_count(1) = 1, route_count(-1) = 0, route_count(-5) = 0.
        + route_count(0..15) so khớp với hàm đếm tay: sinh thật mọi dãy lượt 1/2 có tổng bằng số ô rồi đếm, không dùng công thức.
        + route_count(40) = 165580141 và route_count(80) = 37889062373143906, đo tổng thời gian < 2 giây (cache được xóa trước khi đo để đo lần tính đầu tiên).
--------------------------------------------------------------
7. Kết quả chạy sau khi sửa.
=>
    * `python li_xi.py`:
```
Bản đồ 1 ô: 1 cách đi
Bản đồ 2 ô: 2 cách đi
Bản đồ 5 ô: 8 cách đi
Bản đồ 10 ô: 89 cách đi
Bản đồ 0 ô (đã ở đích): 1 cách đi
Bản đồ 40 ô: 165580141 cách đi
Bản đồ 80 ô: 37889062373143906 cách đi
```
    * `python kiem_tra.py`:
```
Mục 1 - Trường hợp cơ sở (0 ô, 1 ô, số âm): ĐẠT - 0 ô -> 1 cách, 1 ô -> 1 cách, số ô âm -> 0 cách
Mục 2 - Bản đồ nhỏ khớp đếm tay: ĐẠT - Bản đồ 2..15 ô khớp với đếm tay mọi dãy lượt 1/2
Mục 3 - Bản đồ 40, 80 ô trong 2 giây: ĐẠT - Bản đồ 40 và 80 ô đúng, mất 0.037 ms
Mục 4 - Chạy li_xi.py: ĐẠT - python li_xi.py in đúng 7 dòng kết quả
Kết quả: 4/4 mục đạt
```
    * Bảng tóm tắt thay đổi:
    | Vấn đề | Nguyên nhân | Cách sửa |
    |---|---|---|
    | 2 ô ra 1, 5 ô ra 5, 10 ô ra 55 | route_count(0) trả 0 nên mất các cách kết thúc bằng lượt "2" | base case cells <= 1 trả 1 |
    | 0 ô ra 0 | `return cells` với cells = 0 | base case trả 1 |
    | Số ô âm ra số âm | `return cells` với cells âm | thêm `if cells < 0: return 0` |
    | 40 ô đứng yên, 80 ô không mở được | 2 lời gọi chồng lấn, O(2ⁿ) | `@lru_cache(maxsize=None)`, O(n) |
