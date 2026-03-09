"""
Suma de dos vectores de 10 millones de elementos usando multiprocessing
con memoria compartida para evitar overhead de copia.
"""

import multiprocessing as mp
from multiprocessing import shared_memory
import numpy as np
import time
import sys

N = 10_000_000
RUNS = 5


def sum_chunk(args):
    shm_a_name, shm_b_name, shm_c_name, start, end = args
    shm_a = shared_memory.SharedMemory(name=shm_a_name)
    shm_b = shared_memory.SharedMemory(name=shm_b_name)
    shm_c = shared_memory.SharedMemory(name=shm_c_name)
    a = np.ndarray(N, dtype=np.float64, buffer=shm_a.buf)
    b = np.ndarray(N, dtype=np.float64, buffer=shm_b.buf)
    c = np.ndarray(N, dtype=np.float64, buffer=shm_c.buf)

    for i in range(start, end):
        c[i] = a[i] + b[i]

    shm_a.close()
    shm_b.close()
    shm_c.close()


def run_parallel(shm_a, shm_b, shm_c, num_processes):
    chunk_size = N // num_processes
    tasks = []
    for i in range(num_processes):
        start = i * chunk_size
        end = N if i == num_processes - 1 else (i + 1) * chunk_size
        tasks.append((shm_a.name, shm_b.name, shm_c.name, start, end))

    with mp.Pool(processes=num_processes) as pool:
        pool.map(sum_chunk, tasks)

    return np.ndarray(N, dtype=np.float64, buffer=shm_c.buf)


def time_avg(times):
    """Elimina el tiempo mas alto y mas bajo, promedia los 3 restantes."""
    sorted_times = sorted(times)
    trimmed = sorted_times[1:-1]
    return sum(trimmed) / len(trimmed)


def main():
    num_processes = int(sys.argv[1]) if len(sys.argv) > 1 else 1

    np.random.seed(42)
    a_data = np.random.rand(N)
    b_data = np.random.rand(N)
    #usamos memoria compartida para evitar que se recreen los datos tantas veces
    shm_a = shared_memory.SharedMemory(create=True, size=a_data.nbytes)
    shm_b = shared_memory.SharedMemory(create=True, size=b_data.nbytes)
    shm_c = shared_memory.SharedMemory(create=True, size=a_data.nbytes)

    a = np.ndarray(N, dtype=np.float64, buffer=shm_a.buf)
    b = np.ndarray(N, dtype=np.float64, buffer=shm_b.buf)
    a[:] = a_data
    b[:] = b_data

    print(f"Suma de vectores con {N:,} elementos - {num_processes} proceso(s)")
    print(f"Ejecutando {RUNS} veces (se descarta el mejor y el peor)...\n")

    times = []
    for run in range(1, RUNS + 1):
        start = time.perf_counter()
        c = run_parallel(shm_a, shm_b, shm_c, num_processes)
        elapsed = time.perf_counter() - start
        times.append(elapsed)
        print(f"  Ejecucion {run}: {elapsed:.4f} s")

    avg = time_avg(times)
    print(f"\n  Tiempo eliminado (min): {min(times):.4f} s")
    print(f"  Tiempo eliminado (max): {max(times):.4f} s")
    print(f"  Promedio (3 restantes): {avg:.4f} s")

    shm_a.close()
    shm_b.close()
    shm_c.close()
    shm_a.unlink()
    shm_b.unlink()
    shm_c.unlink()

    return avg


if __name__ == "__main__":
    main()
