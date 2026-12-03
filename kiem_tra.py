import os
import subprocess
import sys
import time

import li_xi as module

route_count = module.route_count

HERE = os.path.dirname(os.path.abspath(__file__))


def count_by_hand(cells):
    # Đếm thật bằng cách sinh mọi dãy lượt 1/2 có tổng đúng bằng cells (chỉ dùng cho bản đồ nhỏ)
    if cells < 0:
        return 0
    routes = [[]]
    finished = 0
    while routes:
        next_routes = []
        for route in routes:
            walked = sum(route)
            if walked == cells:
                finished += 1
            for step in (1, 2):
                if walked + step <= cells:
                    next_routes.append(route + [step])
        routes = next_routes
    return finished


def check_base_cases():
    cases = [(0, 1), (1, 1), (-1, 0), (-5, 0)]
    for cells, expected in cases:
        actual = route_count(cells)
        if actual != expected:
            return False, f"route_count({cells}) trả về {actual}, cần {expected}"
    return True, "0 ô -> 1 cách, 1 ô -> 1 cách, số ô âm -> 0 cách"


def check_small_maps():
    expected = {2: 2, 3: 3, 4: 5, 5: 8, 10: 89}
    for cells, value in expected.items():
        if route_count(cells) != value:
            return False, f"route_count({cells}) trả về {route_count(cells)}, cần {value}"
    for cells in range(0, 16):
        if route_count(cells) != count_by_hand(cells):
            return False, f"route_count({cells}) = {route_count(cells)} khác số đếm tay {count_by_hand(cells)}"
    return True, "Bản đồ 2..15 ô khớp với đếm tay mọi dãy lượt 1/2"


def check_big_maps():
    if hasattr(route_count, "cache_clear"):
        route_count.cache_clear()
    start = time.perf_counter()
    value_40 = route_count(40)
    value_80 = route_count(80)
    seconds = time.perf_counter() - start
    if value_40 != 165580141:
        return False, f"route_count(40) trả về {value_40}, cần 165580141"
    if value_80 != 37889062373143906:
        return False, f"route_count(80) trả về {value_80}, cần 37889062373143906"
    if seconds >= 2:
        return False, f"Bản đồ 40 và 80 ô mất {seconds:.2f} giây (cần < 2 giây)"
    return True, f"Bản đồ 40 và 80 ô đúng, mất {seconds * 1000:.3f} ms"


def check_main_program():
    expected = (
        "Bản đồ 1 ô: 1 cách đi\n"
        "Bản đồ 2 ô: 2 cách đi\n"
        "Bản đồ 5 ô: 8 cách đi\n"
        "Bản đồ 10 ô: 89 cách đi\n"
        "Bản đồ 0 ô (đã ở đích): 1 cách đi\n"
        "Bản đồ 40 ô: 165580141 cách đi\n"
        "Bản đồ 80 ô: 37889062373143906 cách đi\n"
    )
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    result = subprocess.run(
        [sys.executable, "li_xi.py"], cwd=HERE, capture_output=True,
        text=True, encoding="utf-8", env=env, timeout=10,
    )
    if result.returncode != 0:
        return False, f"li_xi.py dừng với mã {result.returncode}: {result.stderr.strip()[-200:]}"
    if result.stdout.replace("\r\n", "\n") != expected:
        return False, f"li_xi.py in ra:\n{result.stdout}"
    return True, "python li_xi.py in đúng 7 dòng kết quả"


checks = [
    ("Mục 1 - Trường hợp cơ sở (0 ô, 1 ô, số âm)", check_base_cases),
    ("Mục 2 - Bản đồ nhỏ khớp đếm tay", check_small_maps),
    ("Mục 3 - Bản đồ 40, 80 ô trong 2 giây", check_big_maps),
    ("Mục 4 - Chạy li_xi.py", check_main_program),
]

passed = 0
for name, check in checks:
    try:
        ok, message = check()
    except Exception as error:
        ok, message = False, f"Lỗi khi chạy: {type(error).__name__}: {error}"
    status = "ĐẠT" if ok else "CHƯA ĐẠT"
    print(f"{name}: {status} - {message}")
    if ok:
        passed += 1

print(f"Kết quả: {passed}/{len(checks)} mục đạt")
