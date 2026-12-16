"""
Soal 3 - Route Planning: Layanan Ambulan (UCS dan A*)
NIM  : L0125124 (d1 = 4, d2 = 2, d3 = 6)
"""

import heapq

D3 = 6
BOBOT_TOL_BT = 2 * D3 + 4  # 16 menit untuk d3 = 6

# Graf tidak berarah
GRAPH = {
    "S": {"A": 5, "B": 9},
    "A": {"C": 3, "D": 11, "S": 5},
    "B": {"D": 10, "S": 9, "T": BOBOT_TOL_BT},
    "C": {"A": 3, "E": 4, "T": 11},
    "D": {"A": 11, "B": 10, "E": 11},
    "E": {"C": 4, "D": 11, "T": 6},
    "T": {"B": BOBOT_TOL_BT, "C": 11, "E": 6},
}

HEURISTIC = {
    "S": 12,
    "A": 10,
    "B": 15,
    "C": 8,
    "D": 14,
    "E": 5,
    "T": 0,
}


def format_notasi(path, g):
    """Membentuk notasi simpul_jalur-g sesuai konvensi soal (mis. DSA-16)."""
    simpul = path[-1]
    if len(path) == 1:
        return f"{simpul}-{g}"
    jalur_sebelum = "".join(path[:-1])
    return f"{simpul}_{jalur_sebelum}-{g}"


def run_search(algorithm="UCS", h_map=None):
    """Menjalankan UCS atau A* dengan antrean prioritas dan urutan anak alfabetis."""
    if h_map is None:
        h_map = HEURISTIC

    seq = 0
    # Entry: (priority_key, seq, g, path)
    start_f = 0 if algorithm == "UCS" else h_map["S"]
    agenda = [(start_f, seq, 0, ["S"])]

    print(f"=== Penelusuran {algorithm} (d3 = {D3}, tol B-T = {BOBOT_TOL_BT}) ===")
    print(f"{'Langkah':<8} {'Simpul-E':<18} Simpul Hidup (Agenda)")

    # Langkah 0 sebelum ekspansi pertama
    agenda_str = ", ".join(
        f"{format_notasi(p, g)}" + (f" [f={k}]" if algorithm == "A*" else "")
        for k, _, g, p in agenda
    )
    print(f"{0:<8} {'-':<18} {agenda_str}")

    langkah = 0
    expanded_nodes = []

    while agenda:
        langkah += 1
        key_u, _, g_u, path_u = heapq.heappop(agenda)
        curr = path_u[-1]
        simpul_e_label = format_notasi(path_u, g_u) + (f" [f={key_u}]" if algorithm == "A*" else "")

        if curr == "T":
            print(f"{langkah:<8} {simpul_e_label:<18} Tujuan T diambil dari agenda, berhenti")
            print(f"Rute optimal            : {' -> '.join(path_u)}")
            print(f"Waktu tempuh            : {g_u} menit")
            print(f"Jumlah simpul diekspansi: {len(expanded_nodes)} ({', '.join(expanded_nodes)})\n")
            return path_u, g_u, len(expanded_nodes)

        expanded_nodes.append(curr)

        # Bangkitkan anak menurut urutan abjad, tanpa mengulang simpul pada jalur
        for nxt in sorted(GRAPH[curr].keys()):
            if nxt in path_u:
                continue
            seq += 1
            g_nxt = g_u + GRAPH[curr][nxt]
            path_nxt = path_u + [nxt]
            key_nxt = g_nxt if algorithm == "UCS" else g_nxt + h_map[nxt]
            heapq.heappush(agenda, (key_nxt, seq, g_nxt, path_nxt))

        agenda_sorted = sorted(agenda, key=lambda x: (x[0], x[1]))
        agenda_str = ", ".join(
            f"{format_notasi(p, g)}" + (f" [f={k}]" if algorithm == "A*" else "")
            for k, _, g, p in agenda_sorted
        )
        print(f"{langkah:<8} {simpul_e_label:<18} {agenda_str}")


def hitung_h_bintang(graph, target="T"):
    """Menghitung jarak terpendek sebenarnya h*(n) dari setiap simpul ke T (Dijkstra)."""
    dist = {node: float("inf") for node in graph}
    dist[target] = 0
    pq = [(0, target)]

    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v, w in graph[u].items():
            if d + w < dist[v]:
                dist[v] = d + w
                heapq.heappush(pq, (dist[v], v))
    return dist


if __name__ == "__main__":
    run_search("UCS")
    run_search("A*")

    h_star = hitung_h_bintang(GRAPH, "T")
    print("=== Verifikasi Admissibility h(n) <= h*(n) untuk d3 = 6 ===")
    for n in ["S", "A", "B", "C", "D", "E", "T"]:
        status = "Admissible" if HEURISTIC[n] <= h_star[n] else "Tidak Admissible"
        print(f"Simpul {n}: h(n) = {HEURISTIC[n]:<2}, h*(n) = {h_star[n]:<2} -> {status}")
