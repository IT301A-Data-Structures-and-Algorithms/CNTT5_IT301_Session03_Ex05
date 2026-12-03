from functools import lru_cache


@lru_cache(maxsize=None)
def route_count(cells):
    # Số cách đi hết bản đồ cells ô, mỗi lượt tiến 1 ô hoặc 2 ô.
    # Bản đồ 0 ô: đã ở đích, có đúng 1 cách (không đi). cells âm: 0 cách.
    # (1) Trường hợp cơ sở: âm -> 0 cách; 0 ô -> 1 cách; 1 ô -> 1 cách (chỉ có lượt "1").
    if cells < 0:
        return 0
    if cells <= 1:
        return 1
    # (2) Ghép: lượt đầu tiến 1 ô còn cells - 1 ô, tiến 2 ô còn cells - 2 ô.
    # (3) Mỗi lần gọi cells giảm ít nhất 1 nên luôn tiến về trường hợp cơ sở.
    # @lru_cache ghi nhớ kết quả theo cells: mỗi giá trị 0..cells chỉ tính thật một lần -> O(n).
    return route_count(cells - 1) + route_count(cells - 2)


if __name__ == "__main__":
    for cells in (1, 2, 5, 10):
        print(f"Bản đồ {cells} ô:", route_count(cells), "cách đi")
    print("Bản đồ 0 ô (đã ở đích):", route_count(0), "cách đi")
    print("Bản đồ 40 ô:", route_count(40), "cách đi")
    print("Bản đồ 80 ô:", route_count(80), "cách đi")
