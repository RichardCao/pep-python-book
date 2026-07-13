import concurrent.futures
import sys
import time


def has_gil_status_api() -> bool:
    return hasattr(sys, "_is_gil_enabled")


def gil_status() -> str:
    if not has_gil_status_api():
        return "gil status api unavailable"
    return "gil enabled" if sys._is_gil_enabled() else "gil disabled"


def cpu_task(size: int) -> int:
    total = 0
    for i in range(size):
        total += (i * i) % 97
    return total


def run_threads(workers: int, size: int) -> float:
    started = time.perf_counter()
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(cpu_task, [size] * workers))
    return time.perf_counter() - started


def main() -> None:
    print(sys.version.split()[0])
    print(gil_status())
    elapsed = run_threads(workers=2, size=200_000)
    print("threaded_cpu_seconds", f"{elapsed:.4f}")


if __name__ == "__main__":
    main()

