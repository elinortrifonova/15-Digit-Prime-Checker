import time
import statistics

def is_prime(n):
    if n < 2:
        return False
    if n == 2 or n == 3:
        return True
    if n % 2 == 0:
        return False
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    bases = [2, 325, 9375, 28178, 450775, 9780504, 1795265022]
    for a in bases:
        a = a % n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue

        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True

def benchmark(n, repetitions=10000, batches=10):
    times = []
    for _ in range(batches):
        start = time.perf_counter_ns()
        for _ in range(repetitions):
            is_prime(n)
        end = time.perf_counter_ns()
        elapsed = (end - start) / repetitions / 1000
        times.append(elapsed)
    return {
        "average": statistics.mean(times),
        "minimum": min(times),
        "maximum": max(times),
        "total_checks": repetitions * batches
    }

def main():
    while True:
        value = input(
            "\nВъведете 15-цифрено число (или exit): "
        )
        if value.strip().lower() == "exit":
            print("Край на програмата.")
            break
        try:
            n = int(value)
        except ValueError:
            print("Грешка! Въведете цяло число.")
            continue
        if not (10**14 <= n < 10**15):
            print("Грешка! Числото трябва да е 15-цифрено.")
            continue
        result = is_prime(n)
        if result:
            print("Резултат: Числото е просто.")
        else:
            print("Резултат: Числото е съставно.")
        print("\nИзмерване на производителността...")
        stats = benchmark(n)
        print(f"Общ брой проверки: {stats['total_checks']}")
        print(f"Средно време: {stats['average']:.6f} µs")
        print(f"Минимално време: {stats['minimum']:.6f} µs")
        print(f"Максимално време: {stats['maximum']:.6f} µs")

main()