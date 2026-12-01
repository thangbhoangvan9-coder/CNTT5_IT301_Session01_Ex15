# Phản biện mã do AI viết: báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử

| Bộ | Dữ liệu (buyers, min_orders) | Kết quả đúng | Kết quả của mã AI | Đúng / Sai | Sau khi sửa (hàm 1 / hàm 2) |
|---|---|---|---|---|---|
| 1 | `buyers=['KH01','KH02','KH01','KH03','KH01']`, `min_orders=3` | `['KH01']` | `[]` | Sai | `['KH01']` / `['KH01']` |
| 2 | `buyers=['KH03','KH01','kh03 ','KH02',' kh01','KH03']`, `min_orders=2` | `['KH01','KH03']` | `[]` | Sai | `['KH01','KH03']` / `['KH01','KH03']` |
| 3 | `buyers=['KH09','KH02','KH09','KH02']`, `min_orders=1` | `['KH02','KH09']` | `['KH09','KH02']` | Sai | `['KH02','KH09']` / `['KH02','KH09']` |
| 4 | `buyers=['KH01','KH01']`, `min_orders=2` | `['KH01']` | `[]` | Sai | `['KH01']` / `['KH01']` |
| 5 | `buyers=['KH01','KH02','KH01','KH03','KH01']`, `min_orders=2` | `['KH01']` | `['KH01']` | Đúng | `['KH01']` / `['KH01']` |
| 6 | `buyers=50000 đơn, 25000 khách`, `min_orders=2` | 25000 khách | (rất chậm) | Sai về hiệu năng | 25000 khách / 25000 khách |

## 2. Các lỗi tìm được

| Lỗi | Bộ dữ liệu làm lộ lỗi | Dòng lệnh gây lỗi | Nguyên nhân |
|---|---|---|---|
| 1. Ngưỡng: dùng `>` thay vì `>=` | Bộ 1, 4 | `buyers.count(b) > min_orders` | Đề yêu cầu "từ min_orders đơn trở lên" (>=), mã dùng `>` nên khách có đúng min_orders bị loại |
| 2. Không chuẩn hóa mã khách | Bộ 2 | (toàn bộ hàm) | Mã khách có thể viết thường, thừa space như `"kh03 "`, `" kh01"` - cần `.strip().upper()` trước khi đếm |
| 3. Kết quả không xếp tăng dần | Bộ 3 | `result.append(b)` trong vòng lặp | Thêm theo thứ tự gặp đầu tiên, không sort theo mã khách |
| 4. Hiệu năng O(n²) | Bộ 6 | `buyers.count(b)` trong vòng lặp | `count()` duyệt toàn bộ list O(n), gọi n lần → O(n²). 50k đơn mất hàng chục giây |

### Chạy tay lỗi 1 (Ngưỡng: `>` thay vì `>=`)

Bộ dữ liệu nhỏ nhất: `buyers=['KH01','KH01']`, `min_orders=2`

| Lượt | b | buyers.count(b) | count > 2? | b not in result? | result |
|---|---|---|---|---|---|
| 1 | 'KH01' | 2 | False (2 > 2 = False) | True | [] |
| 2 | 'KH01' | 2 | False | True | [] |

Kết quả: `[]` (sai - thiếu KH01). Sửa: `count >= min_orders`.

### Chạy tay lỗi 2 (Không chuẩn hóa mã khách)

Bộ dữ liệu nhỏ nhất: `buyers=['KH01',' kh01']`, `min_orders=2`

| Lượt | b | buyers.count(b) | count >= 2? | result |
|---|---|---|---|---|
| 1 | 'KH01' | 1 | False | [] |
| 2 | ' kh01' | 1 | False | [] |

Kết quả: `[]` (sai - KH01 và kh01 là cùng 1 khách, có 2 đơn). Cần normalize trước khi đếm.

### Chạy tay lỗi 3 (Kết quả không xếp tăng dần)

Bộ dữ liệu nhỏ nhất: `buyers=['KH09','KH02','KH09','KH02']`, `min_orders=1`

| Lượt | b | count >= 1? | b not in result? | result |
|---|---|---|---|---|
| 1 | 'KH09' | True | True | ['KH09'] |
| 2 | 'KH02' | True | True | ['KH09','KH02'] |
| 3 | 'KH09' | True | False | ['KH09','KH02'] |
| 4 | 'KH02' | True | False | ['KH09','KH02'] |

Kết quả: `['KH09','KH02']` (sai - phải là `['KH02','KH09']`). Cần `result.sort()` trước khi trả về.

## 3. Độ phức tạp thật của mã AI

**Số lần so sánh của `count()` với n đơn của n khách khác nhau:**
- `count()` duyệt toàn bộ list `buyers` (n phần tử) → n so sánh
- Vòng lặp `for b in buyers` chạy n lần
- Tổng: n × n = **n² so sánh**

**Số lần so sánh của `in result`:**
- `result` tối đa có n phần tử (khi mọi khách khác nhau và min_orders=1)
- `b not in result` duyệt list `result` → trung bình n/2 so sánh
- Gọi n lần → **~n²/2 so sánh**

**Big-O thời gian: O(n²)** (không phải O(n) như AI nói)
**Bộ nhớ phụ: O(n)** cho `result` (không phải O(1))

**Thời gian đo với 10.000 đơn (5000 khách): ~3.13 giây**
**Ước lượng 50.000 đơn: ~78 giây** (tăng 25 lần vì O(n²))
(Máy: Windows, Python 3.x)

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI | Quyết định | Lý do |
|---|---|---|
| Vòng lặp `for b in buyers` | **Sửa** | Giữ ý tưởng duyệt đơn hàng, nhưng phải duyệt trên list đã chuẩn hóa |
| `buyers.count(b) > min_orders` | **Sửa** | 1) Đổi `>` thành `>=`; 2) Không dùng `count()` trong vòng lặp (O(n²)) - thay bằng đếm 1 lần |
| `b not in result` và `append` | **Sửa** | Giữ logic tránh trùng, nhưng chuyển sang dùng list đếm hoặc sort + duyệt |
| Giá trị trả về `result` | **Giữ** | Trả về list mã khách đã chuẩn hóa, đúng yêu cầu |
| Lời giải thích "O(n), bộ nhớ phụ O(1)" | **Loại bỏ** | Sai - thực tế O(n²) thời gian, O(n) bộ nhớ |

## 5. Giải pháp thứ hai

**Ý tưởng:** 
1. Chuẩn hóa tất cả mã khách: `.strip().upper()` → list mới
2. Sort list chuẩn hóa → các mã cùng khách nằm liền nhau
3. Duyệt 1 lần đếm số đơn liên tiếp của mỗi khách (O(n))
4. Lọc khách có count >= min_orders, thêm vào kết quả (đã sẵn sàng sort)

**Mã giả:**
```
function loyal_customers_fast(buyers, min_orders):
    # B1: Chuẩn hóa
    norm = [b.strip().upper() for b in buyers]
    # B2: Sort
    norm.sort()
    # B3: Duyệt 1 lần đếm và lọc
    result = []
    i = 0
    while i < len(norm):
        j = i + 1
        while j < len(norm) and norm[j] == norm[i]:
            j += 1
        count = j - i
        if count >= min_orders:
            result.append(norm[i])
        i = j
    return result
```

| Tiêu chí | Mã AI đã sửa | Giải pháp thứ hai |
|---|---|---|
| Thời gian (Big-O) | O(n²) do count() | **O(n log n)** do sort (n log n) + duyệt 1 lần (n) |
| Bộ nhớ phụ (Big-O) | O(n) cho result | **O(n)** cho list chuẩn hóa + result |
| Thời gian đo với 50.000 đơn | ~78 giây | **~0.02 giây** |
| Dễ đọc | Trung bình (logic đơn giản nhưng chậm) | **Tốt** (sort + duyệt 1 lần, logic rõ ràng) |
| Phù hợp với 100 đơn | Có (đủ nhanh) | Có (nhanh hơn) |
| Phù hợp với 50.000 đơn | **Không** (quá chậm) | **Có** (hoàn toàn đủ nhanh) |

**Giải pháp chọn cho báo cáo quý: Giải pháp thứ hai (loyal_customers_fast)**
Lý do: Gian hàng lớn có 50.000 đơn/quý. Mã AI sửa vẫn O(n²) mất ~78 giây - không chấp nhận được. Giải pháp thứ hai O(n log n) chạy ~0.02 giây, phù hợp hoàn toàn cho cả gian hàng nhỏ và lớn.
