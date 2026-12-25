"""
    Ghế trống giảm, cùng ghế giờ tăng, phòng tăng
    
"""

def compare_film(film1, film2):
    if film1["seat_code"] != film2["seat_code"]:
        return film1["seat_code"] > film2["seat_code"]
    elif film1["time"] != film2["time"]:
        return film1["time"] < film2["time"]
    else:
        return film1["room"] < film2["room"]

def merge(left, right):
    result = []
    i = j = 0
    while i<len(left) and j<len(right):
        if compare_film(right[j], left[i]):
            result.append(right[j])
            j += 1
        else:
            result.append(left[i])
            i += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def merge_sort(a):
    if len(a) <= 1:
        return a[:]
    mid = len(a) // 2
    left = merge_sort(a[:mid])
    right = merge_sort(a[mid:])
    return merge(left, right)

samples = [
    {"id":"phim1","name":"Mai","room":"C01","time":"11:00","seat_code":"A01"},
    {"id":"phim2","name":"Doremon","room":"C02","time":"10:00","seat_code":"C01"},
    {"id":"phim3","name":"Mai","room":"C01","time":"09:00","seat_code":"C01"},
    {"id":"phim4","name":"Pokemon","room":"C03","time":"13:00","seat_code":"C01"},
    {"id":"phim5","name":"Mai","room":"C02","time":"08:00","seat_code":"A02"}
]

result = merge_sort(samples)
print("Danh sách sắp xếp các bộ phim: ")
for f in result:
    print(f["id"],f["name"],f["room"],f["time"],f["seat_code"])