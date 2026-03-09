"""
Suma de dos vectores de 10 millones de elementos usando numpy (SIMD).
"""

import numpy as np
import time

N = 10_000_000
RUNS = 5


def time_avg(times):
    """Elimina el tiempo mas alto y mas bajo"""
    sorted_times = sorted(times)
    trimmed = sorted_times[1:-1]
    return sum(trimmed) / len(trimmed)


def main():
    np.random.seed(42)
    a = np.random.rand(N)
    b = np.random.rand(N)

    print(f"Suma de vectores con {N:,} elementos -  (SIMD)")
    print(f"Ejecutando {RUNS} veces (se descarta el mejor y el peor)...\n")

    times = []
    for run in range(1, RUNS + 1):
        start = time.perf_counter()
        #esto es para forzar que haga el calculo
        c = a + b
        elapsed = time.perf_counter() - start
        times.append(elapsed)
        print(f"  Ejecucion {run}: {elapsed:.6f} s")

    avg = time_avg(times)
    print(f"\n  Tiempo eliminado (min): {min(times):.6f} s")
    print(f"  Tiempo eliminado (max): {max(times):.6f} s")
    print(f"  Promedio (3 restantes): {avg:.6f} s")

    return avg


if __name__ == "__main__":
    main()
