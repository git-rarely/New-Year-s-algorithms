import time
import tracemalloc
import math
from random import shuffle

plants = ['apple', 'banana', 'carrot', 'spinach', 'orange',
          'potato', 'grape', 'broccoli', 'pear', 'tomato',
          'mango', 'onion', 'peach', 'cucumber', 'cherry',
          'pepper', 'lemon', 'pumpkin', 'plum', 'lettuce']

shuffle(plants)
plants.sort()

x = input("Введите фрукт для поиска: ").lower()

def namka(f):
    def w(*a):
        t = time.perf_counter()
        tracemalloc.start()
        r = f(*a)
        peak = tracemalloc.get_traced_memory()[1]
        tracemalloc.stop()
        print(f"Время: {time.perf_counter()-t:.6f} с, Память: {peak/1024:.2f} КБ")
        return r
    return w

@namka
def jump_search(v, x):
    n = len(v)
    step = int(math.sqrt(n))
    prev = 0

    while prev < n and v[min(step, n) - 1] < x:
        prev = step
        step += int(math.sqrt(n))

        if prev >= n:
            return -1

    while prev < min(step, n):
        if v[prev] == x:
            return prev
        prev += 1

    return -1

result = jump_search(plants, x)

if result != -1:
    print("Продукт найден! Индекс:", result)
else:
    print("Продукт не найден!")