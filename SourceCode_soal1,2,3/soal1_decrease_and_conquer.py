"""
Soal 1 - Decrease and Conquer: Pencarian pada Data Terurut
NIM  : L0125124 (d1 = 4, d2 = 2, d3 = 6)
"""

# Data soal untuk d1 = 4 (indeks mulai dari 1 sesuai konvensi soal 1a)
P_1IDX = [None, 12, 19, 27, 33, 41, 48, 56, 62, 70, 77, 85, 93]
Q_1IDX = [None, 2, 3, 5, 6, 8, 9, 11, 12, 14, 15, 17, 2048]
K_P = 62
K_Q = 17


def trace_binary_search(A, K, nama_larik="A"):
    """Penelusuran binary search berbasis indeks 1."""
    i, j = 1, len(A) - 1
    langkah = 0
    riwayat = []

    while i <= j:
        langkah += 1
        mid = (i + j) // 2
        val = A[mid]
        if val == K:
            keputusan = f"{val} = {K} -> ditemukan (idx = {mid}), berhenti"
            riwayat.append((langkah, i, j, mid, val, keputusan))
            break
        elif val < K:
            keputusan = f"{val} < {K} -> geser ke kanan (i <- {mid + 1})"
            riwayat.append((langkah, i, j, mid, val, keputusan))
            i = mid + 1
        else:
            keputusan = f"{val} > {K} -> geser ke kiri (j <- {mid - 1})"
            riwayat.append((langkah, i, j, mid, val, keputusan))
            j = mid - 1

    print(f"=== Binary Search untuk K = {K} pada {nama_larik} ===")
    print(f"{'Langkah':<8} {'i':<4} {'j':<4} {'mid':<5} {nama_larik+'(mid)':<8} Keputusan")
    for row in riwayat:
        print(f"{row[0]:<8} {row[1]:<4} {row[2]:<4} {row[3]:<5} {row[4]:<8} {row[5]}")
    print(f"Jumlah probe: {langkah}\n")
    return langkah


def trace_interpolation_search(A, K, nama_larik="A"):
    """Penelusuran interpolation search berbasis indeks 1."""
    i, j = 1, len(A) - 1
    langkah = 0
    riwayat = []

    while i <= j and A[i] <= K <= A[j]:
        langkah += 1
        if A[i] == A[j]:
            mid = i
        else:
            mid = i + ((j - i) * (K - A[i])) // (A[j] - A[i])
        val = A[mid]
        if val == K:
            keputusan = f"{val} = {K} -> ditemukan (idx = {mid}), berhenti"
            riwayat.append((langkah, i, j, mid, val, keputusan))
            break
        elif val < K:
            keputusan = f"{val} < {K} -> geser ke kanan (i <- {mid + 1})"
            riwayat.append((langkah, i, j, mid, val, keputusan))
            i = mid + 1
        else:
            keputusan = f"{val} > {K} -> geser ke kiri (j <- {mid - 1})"
            riwayat.append((langkah, i, j, mid, val, keputusan))
            j = mid - 1

    print(f"=== Interpolation Search untuk K = {K} pada {nama_larik} ===")
    print(f"{'Langkah':<8} {'i':<4} {'j':<4} {'mid':<5} {nama_larik+'(mid)':<8} Keputusan")
    for row in riwayat:
        print(f"{row[0]:<8} {row[1]:<4} {row[2]:<4} {row[3]:<5} {row[4]:<8} {row[5]}")
    print(f"Jumlah probe: {langkah}\n")
    return langkah


def interpolation_search(A, K):
    """
    Implementasi interpolation search yang telah diperbaiki (indeks mulai dari 0).
    Perbaikan terhadap kode pada soal 1b:
    1. Baris 8: ubah 'i = mid' menjadi 'i = mid + 1' agar tidak terjadi infinite loop.
    2. Baris 3: tambahkan syarat batas nilai 'A[i] <= K <= A[j]' agar mid tidak keluar indeks.
    3. Baris 4: tangani kondisi 'A[i] == A[j]' sebelum pembagian agar tidak ZeroDivisionError.
    """
    if not A:
        return -1

    i, j = 0, len(A) - 1
    while i <= j and A[i] <= K <= A[j]:
        if A[i] == A[j]:
            return i if A[i] == K else -1

        mid = i + (j - i) * (K - A[i]) // (A[j] - A[i])
        if A[mid] == K:
            return mid
        elif A[mid] < K:
            i = mid + 1
        else:
            j = mid - 1
    return -1


if __name__ == "__main__":
    # Bagian 1a: Penelusuran 1-based index
    trace_binary_search(P_1IDX, K_P, "P")
    trace_binary_search(Q_1IDX, K_Q, "Q")
    trace_interpolation_search(P_1IDX, K_P, "P")
    trace_interpolation_search(Q_1IDX, K_Q, "Q")

    # Bagian 1b: Uji kode Python perbaikan (0-based index) sesuai dokumen
    P = [12, 19, 27, 33, 41, 48, 56, 62, 70, 77, 85, 93]
    Q = [2, 3, 5, 6, 8, 9, 11, 12, 14, 15, 17, 2048]

    print("=== Uji Interpolation Search Perbaikan (Indeks 0) ===")
    print("Cari KP=62 di P  :", interpolation_search(P, 62))
    print("Cari KQ=17 di Q  :", interpolation_search(Q, 17))
    print("Cari K=50 di P   :", interpolation_search(P, 50))