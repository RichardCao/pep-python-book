import concurrent.futures
import sys
import sysconfig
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
        results = list(pool.map(cpu_task, [size] * 4))
        assert len(set(results)) == 1
    return time.perf_counter() - started


def main() -> None:
    print(sys.version.split()[0])
    print("Py_GIL_DISABLED", sysconfig.get_config_var("Py_GIL_DISABLED"))
    print(gil_status())
    for workers in (1, 2):
        samples = [run_threads(workers, 200_000) for trial in range(3)]
        print("workers", workers, "seconds", [round(value, 4) for value in samples])


if __name__ == "__main__":
    main()

