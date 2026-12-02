"""Nghiên cứu cách đo thời gian report_fast."""
import statistics
import time
import timeit
from bao_cao_ca import make_big_orders, report_fast


orders = make_big_orders(50000)

perf_times = []
for _ in range(20):
    started = time.perf_counter()
    report_fast(orders, 3)
    perf_times.append(time.perf_counter() - started)

timeit_times = timeit.repeat(
    "report_fast(orders, 3)",
    globals={"report_fast": report_fast, "orders": orders},
    repeat=5,
    number=10,
)

print("20 lần perf_counter:")
print(f"nhỏ nhất: {min(perf_times) * 1000:.3f} ms")
print(f"lớn nhất: {max(perf_times) * 1000:.3f} ms")
print(f"trung vị: {statistics.median(perf_times) * 1000:.3f} ms")
print("timeit.repeat(repeat=5, number=10):")
print(f"nhỏ nhất: {min(timeit_times) * 1000:.3f} ms cho 10 lần")
print(f"lớn nhất: {max(timeit_times) * 1000:.3f} ms cho 10 lần")
print(f"trung vị: {statistics.median(timeit_times) * 1000:.3f} ms cho 10 lần")
