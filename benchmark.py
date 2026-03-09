"""
Benchmark completo: ejecuta ambas versiones con 1, 2, 4 y 8 procesos.
Para cada configuracion: 5 ejecuciones, se elimina el mejor y peor tiempo,
se promedian los 3 restantes. Calcula speedup y eficiencia.
Uso: python benchmark.py
"""

import subprocess
import sys
import re

PROCESS_COUNTS = [1, 2, 4, 8]


def run_and_get_avg(cmd):
    #esto solo es para correr el script que queremos
    result = subprocess.run(
        [sys.executable] + cmd,
        capture_output=True, text=True
    )
    print(result.stdout)
    if result.stderr:
        print(result.stderr)
    match = re.search(r"Promedio \(3 restantes\):\s+([\d.]+)", result.stdout)
    return float(match.group(1)) if match else None


def main():
    print("=" * 60)
    print("BENCHMARK: Suma de vectores - 10,000,000 elementos")
    print("5 ejecuciones por config, se descarta min y max")
    print("=" * 60)

    # Version con procesos
    process_times = {}
    for n in PROCESS_COUNTS:
        print(f"\n{'─' * 60}")
        print(f"VERSION PROCESOS - {n} proceso(s)")
        print(f"{'─' * 60}")
        avg = run_and_get_avg(["vector_sum_processes.py", str(n)])
        process_times[n] = avg

    # Version numpy
    print(f"\n{'─' * 60}")
    print("VERSION NUMPY (SIMD)")
    print(f"{'─' * 60}")
    numpy_time = run_and_get_avg(["vector_sum_numpy.py"])

    base_time = process_times[1]

    print(f"\n{'=' * 60}")
    print("RESULTADOS - VERSION CON PROCESOS")
    print(f"{'=' * 60}")
    print(f"{'Procesos':<12} {'Promedio (s)':<15} {'Speedup':<12} {'Eficiencia':<12}")
    print(f"{'─' * 51}")
    for n in PROCESS_COUNTS:
        t = process_times[n]
        speedup = base_time / t
        efficiency = speedup / n
        print(f"{n:<12} {t:<15.4f} {speedup:<12.4f} {efficiency:<12.4f}")

    # Comparacion con numpy
    print(f"\n{'=' * 60}")
    print("COMPARACION: PROCESOS vs NUMPY")
    print(f"{'=' * 60}")
    print(f"{'Version':<25} {'Promedio (s)':<15}")
    print(f"{'─' * 40}")
    for n in PROCESS_COUNTS:
        print(f"Procesos ({n} hilo{'s' if n > 1 else ''}){'':.<13} {process_times[n]:.4f}")
    print(f"{'NumPy (SIMD)':<25} {numpy_time:.6f}")

    print(f"\n--- Factores de mejora (numpy) ---")
    for n in PROCESS_COUNTS:
        factor = process_times[n] / numpy_time
        print(f"  vs {n} proceso(s): {factor:.2f}x mas rapido")

    best_process_time = min(process_times.values())
    best_n = min(process_times, key=process_times.get)
    print(f"\nMejor version con procesos: {best_n} hilo(s) ({best_process_time:.4f} s)")
    print(f"Tiempo numpy:               {numpy_time:.6f} s")
    print(f"Numpy es {best_process_time / numpy_time:.2f}x mas rapido que la mejor version con procesos.")


if __name__ == "__main__":
    main()
