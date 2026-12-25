"""
    1. Cài đặt 1 hàm để so sánh  bộ phim với nhau
        - Nếu tên bộ phim khác nhau thì so sánh tên với nhau
        - Nếu tên bộ phim giống nhau thì so sánh giờ chiếu với nhau
"""
def compare_film(film1, film2):
    if film1["name"] != film2["name"]:
        return film1["name"] < film2["name"]
    else:
        return film1["time"] < film2["time"]

"""
    2. Cài đặt sắp xếp theo thuật toán merge sort
"""

def merge(left, right):
    result = []
    i = j = 0
    while i<len(left) and j<len(right):
        if compare_film(left[i], right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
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
    {"id":"phim1","name":"Mai","room":"C01","time":"11:00"},
    {"id":"phim2","name":"Doremon","room":"C02","time":"10:00"},
    {"id":"phim3","name":"Mai","room":"C01","time":"09:00"},
    {"id":"phim4","name":"Pokemon","room":"C03","time":"13:00"},
    {"id":"phim5","name":"Mai","room":"C02","time":"08:00"}
]

result = merge_sort(samples)
print("Danh sách sắp xếp các bộ phim: ")
for f in result:
    print(f["id"],f["name"],f["room"],f["time"])