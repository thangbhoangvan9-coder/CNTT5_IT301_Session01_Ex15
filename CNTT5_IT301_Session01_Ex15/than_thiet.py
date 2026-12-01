"""Báo cáo khách hàng thân thiết của gian hàng Shopee."""

# Giữ nguyên ý tưởng AI: duyệt list, dùng count(), nhưng sửa 3 lỗi logic
def loyal_customers(buyers, min_orders):
    norm = [b.strip().upper() for b in buyers]
 
    result = []
    for b in norm:
        if norm.count(b) >= min_orders and b not in result:
            result.append(b)

    result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    norm = [b.strip().upper() for b in buyers]
    norm.sort()
    result = []
    i = 0
    n = len(norm)
    while i < n:
        j = i + 1
        while j < n and norm[j] == norm[i]:
            j += 1
        count = j - i
        
        if count >= min_orders:
            result.append(norm[i])
    
        i = j
    
    return result


if __name__ == "__main__":
    test_cases = [
        (["KH01", "KH02", "KH01", "KH03", "KH01"], 3, ["KH01"]),
        (["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2, ["KH01", "KH03"]),
        (["KH09", "KH02", "KH09", "KH02"], 1, ["KH02", "KH09"]),
        (["KH01", "KH01"], 2, ["KH01"]),
        (["KH01", "KH02", "KH01", "KH03", "KH01"], 2, ["KH01"]),
    ]
    
    print("=" * 60)
    print("KIỂM TRA CÁC HÀM")
    print("=" * 60)
    
    for idx, (buyers, min_orders, expected) in enumerate(test_cases, 1):
        r1 = loyal_customers(buyers, min_orders)
        r2 = loyal_customers_fast(buyers, min_orders)
        ok1 = "✓" if r1 == expected else "✗"
        ok2 = "✓" if r2 == expected else "✗"
        print(f"Bộ {idx}: buyers={buyers}, min={min_orders}")
        print(f"  Mong đợi: {expected}")
        print(f"  loyal_customers: {r1} {ok1}")
        print(f"  loyal_customers_fast: {r2} {ok2}")
        print()
    
    import time
    buyers_large = ["KH" + str(i % 25000).zfill(5) for i in range(50000)]
    min_orders = 2
    
    print("=" * 60)
    print("HIỆU NĂNG 50.000 ĐƠN")
    print("=" * 60)
    
    start = time.time()
    r1 = loyal_customers(buyers_large, min_orders)
    t1 = time.time() - start
    print(f"loyal_customers: {len(r1)} khách, {t1:.2f}s")
    
    start = time.time()
    r2 = loyal_customers_fast(buyers_large, min_orders)
    t2 = time.time() - start
    print(f"loyal_customers_fast: {len(r2)} khách, {t2:.4f}s")
