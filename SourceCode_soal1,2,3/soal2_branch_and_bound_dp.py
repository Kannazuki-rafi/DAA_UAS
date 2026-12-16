"""
Soal 2 - Branch and Bound dan Program Dinamis: Penugasan Asisten Praktikum
NIM  : L0125124 (d1 = 4, d2 = 2, d3 = 6)
"""

import heapq
import math
from itertools import combinations

INF = math.inf
D2 = 2

ASISTEN = ["a", "b", "c", "d"]
KELAS = [1, 2, 3, 4]

# Matriks ongkos awal untuk d2 = 2:
# C[0][0] = 11 - d2 = 9, C[2][2] = d2 + 2 = 4
COST_MATRIX = [
    [11 - D2, 9, 13, 9],
    [12, 2, 14, 12],
    [10, 12, D2 + 2, 5],
    [12, 3, 12, 13],
]


def reduksi_matriks(matriks):
    """Mereduksi baris terlebih dahulu lalu kolom, mengembalikan (matriks_baru, total_pengurang)."""
    n = len(matriks)
    m = [row[:] for row in matriks]
    total_r = 0

    # Reduksi baris
    for i in range(n):
        finite_vals = [x for x in m[i] if x != INF]
        if finite_vals:
            min_row = min(finite_vals)
            if min_row > 0:
                total_r += min_row
                for j in range(n):
                    if m[i][j] != INF:
                        m[i][j] -= min_row

    # Reduksi kolom
    for j in range(n):
        finite_vals = [m[i][j] for i in range(n) if m[i][j] != INF]
        if finite_vals:
            min_col = min(finite_vals)
            if min_col > 0:
                total_r += min_col
                for i in range(n):
                    if m[i][j] != INF:
                        m[i][j] -= min_col

    return m, total_r


def solve_branch_and_bound(cost):
    """Menyelesaikan penugasan minimum dengan Branch and Bound matriks tereduksi."""
    n = len(cost)
    r_root, c_hat_root = reduksi_matriks(cost)

    node_counter = 1
    # Tuple heap: (c_hat, node_id, level, assignment_list, reduced_matrix)
    live_nodes = [(c_hat_root, node_counter, 0, [], r_root)]
    e_nodes_history = []

    print("=== 2a. Branch and Bound (Matriks Tereduksi) ===")
    print(f"Simpul 1 (Akar): c_hat = {c_hat_root}")

    while live_nodes:
        c_hat_u, id_u, level, assign, mat_u = heapq.heappop(live_nodes)
        e_nodes_history.append((id_u, c_hat_u, assign))

        if level == n:
            total_cost = sum(cost[i][j] for i, j in assign)
            print(f"\nSimpul-E terpilih adalah daun: Simpul {id_u} (c_hat = {c_hat_u})")
            print("Penugasan optimum:")
            for i, j in assign:
                print(f"  Asisten {ASISTEN[i]} -> Kelas {j + 1} (ongkos = {cost[i][j]})")
            print(f"Total ongkos minimum        : {total_cost} jam")
            print(f"Jumlah simpul dibangkitkan  : {node_counter}")
            print(f"Jumlah simpul-E diekspansi  : {len(e_nodes_history) - 1}\n")
            return assign, total_cost, node_counter

        used_cols = {j for _, j in assign}
        print(f"\nEkspansi Simpul-E = Simpul {id_u} (c_hat = {c_hat_u}, aras {level + 1}: asisten {ASISTEN[level]}):")

        for j in range(n):
            if j in used_cols:
                continue
            node_counter += 1
            a_ij = mat_u[level][j]

            # Salin matriks, ganti baris 'level' dan kolom 'j' menjadi INF
            mat_child = [row[:] for row in mat_u]
            for col in range(n):
                mat_child[level][col] = INF
            for row in range(n):
                mat_child[row][j] = INF

            mat_reduced, r_child = reduksi_matriks(mat_child)
            c_hat_child = c_hat_u + a_ij + r_child
            new_assign = assign + [(level, j)]
            heapq.heappush(live_nodes, (c_hat_child, node_counter, level + 1, new_assign, mat_reduced))

            print(
                f"  Simpul {node_counter} ({ASISTEN[level]} -> Kelas {j + 1}): "
                f"c_hat = {c_hat_u} + {a_ij} + {r_child} = {c_hat_child}"
            )


def solve_dynamic_programming(cost):
    """Menyelesaikan penugasan minimum dengan Program Dinamis f(k, S)."""
    n = len(cost)
    f = {}
    choice = {}

    print("=== 2b. Program Dinamis f(k, S) ===")
    print(f"{'Tahap':<10} {'Himpunan S':<16} {'f(k, S)':<10} {'j*'}")

    # Tahap k dari n-1 (asisten d) mundur ke 0 (asisten a)
    for k in range(n - 1, -1, -1):
        ukuran_s = n - k
        for subset in combinations(range(n), ukuran_s):
            s_frozen = frozenset(subset)
            if k == n - 1:
                j = subset[0]
                f[(k, s_frozen)] = cost[k][j]
                choice[(k, s_frozen)] = j
            else:
                best_val = INF
                best_j = -1
                for j in subset:
                    rem = frozenset(x for x in subset if x != j)
                    val = cost[k][j] + f[(k + 1, rem)]
                    if val < best_val:
                        best_val = val
                        best_j = j
                f[(k, s_frozen)] = best_val
                choice[(k, s_frozen)] = best_j

            s_label = "{" + ", ".join(str(x + 1) for x in subset) + "}"
            print(f"k={k + 1} ({ASISTEN[k]})  {s_label:<16} {f[(k, s_frozen)]:<10} {choice[(k, s_frozen)] + 1}")

    # Rekonstruksi solusi
    s_curr = frozenset(range(n))
    hasil = []
    for k in range(n):
        j_opt = choice[(k, s_curr)]
        hasil.append((k, j_opt))
        s_curr = frozenset(x for x in s_curr if x != j_opt)

    total = f[(0, frozenset(range(n)))]
    print("\nRekonstruksi Penugasan Optimum (DP):")
    for k, j in hasil:
        print(f"  Asisten {ASISTEN[k]} -> Kelas {j + 1} (ongkos = {cost[k][j]})")
    print(f"Total ongkos minimum: {total} jam (jumlah status unik: {len(f)})")
    return hasil, total


if __name__ == "__main__":
    solve_branch_and_bound(COST_MATRIX)
    solve_dynamic_programming(COST_MATRIX)
