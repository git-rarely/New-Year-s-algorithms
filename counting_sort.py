import time
import tracemalloc
from random import randint

numbers = []

while len(numbers) < 50:
    num = randint(0, 50)
    numbers.append(num)

def New_Year(f):
    def w(*a):
        t = time.perf_counter()
        tracemalloc.start()
        r = f(*a)
        peak = tracemalloc.get_traced_memory()[1]
        tracemalloc.stop()
        print(f"Время: {time.perf_counter()-t:.6f} с, Память: {peak/1024:.2f} КБ")
        return r
    return w

@New_Year
def counting_sort(v):
    if not v:
        return []

    minimum = min(v)
    maximum = max(v)

    count = [0] * (maximum - minimum + 1)

    for x in v:
        count[x - minimum] += 1

    result = []

    for i in range(len(count)):
        for j in range(count[i]):
            result.append(i + minimum)

    return result

print("Исходный список:", numbers)
print("Отсортированный список:", counting_sort(numbers))
