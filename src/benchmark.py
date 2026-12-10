from math import log2

import src.generators as gen
import src.sort as sort
import time
import csv

def write_csv(filename, data) -> None:
    with open(filename, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(data)

def benchmark(seed, func):

    try:
        with open('results.csv', 'r', newline='') as f:
            reader = csv.reader(f)
            counter = 0
            for _ in reader:
                counter += 1
    except FileNotFoundError:
        counter = 0

    if counter == 0:
        with open('results.csv', 'a', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(["Алгоритм сортировки", "Seed", "Длина списка", "Экспериментальная длительность сортировки", "Экспериментальное отношение длительностей", "Ожидаемое отношение длительностей"])

    sizes = [100, 500, 1000, 5000, 10000]

    current_time = 0
    current_waited = 0

    for size in sizes:
        arr = gen.generate_unique(size, seed)
        times = []
        for i in range(5):
            test_arr = arr.copy()
            start = time.perf_counter()
            func(test_arr)
            end = time.perf_counter()
            res = end - start
            times.append(res)
        mid = sum(times) / len(times)

        match func.__name__:
            case 'quick_sort':
                waited_time = size * log2(size)
            case 'bubble_sort':
                waited_time = size**2
            case _:
                waited_time = 0

        if not current_time:
            current_time = mid

        if not current_waited:
            current_waited = waited_time

        write_csv('results.csv', [func.__name__, seed, size, mid, mid/current_time, waited_time/current_waited])

benchmark(67, sort.bubble_sort)

