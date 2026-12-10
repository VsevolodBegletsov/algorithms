import random

def check(length: int, seed: int) -> None:
    if length <= 1:
        raise ValueError('Длина должна быть больше 1')

    if not isinstance(length, int) or isinstance(length, bool):
        raise TypeError("Длина должна быть int")

    if not isinstance(seed, int) or isinstance(seed, bool):
        raise TypeError("Семя должно быть int")

def check_unique(unique_values: int) -> None:
    if unique_values <= 0:
        raise ValueError("Кол-во уникальных элементов должно быть больше 0")

def generate_random(length: int, seed: int) -> list:
    check(length, seed)
    gen = random.Random(seed)
    arr = [gen.randint(0, 100) for i in range(length)]
    return arr

def generate_sorted(length: int, seed: int) -> list:
    arr = generate_random(length, seed)
    arr = sorted(arr)
    return arr

def generate_reversed(length: int, seed: int) -> list:
    arr = generate_random(length, seed)
    arr = [arr[x] for x in range(length-1, -1, -1)]
    return arr

def generate_almost_sorted(length: int, seed: int) -> list:
    gen = random.Random(seed)
    arr = generate_sorted(length, seed)
    a, b = gen.sample(range(length), 2)[0], gen.sample(range(length), 2)[1]
    arr[a], arr[b] = arr[b], arr[a]
    return arr



def generate_duplicates(length: int, seed: int, unique_values: int) -> list:
    check(length, seed)
    check_unique(unique_values)
    gen = random.Random(seed)
    return [gen.randint(0, unique_values - 1) for i in range(length)]

def generate_unique(length: int, seed: int) -> list:
    gen = random.Random(seed)
    return gen.sample(range(length * 10), length)

#print(generate_duplicates(6, 30, 20))
