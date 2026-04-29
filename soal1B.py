import networkx as nx

# Inisialisasi Graph
G_jawa = nx.Graph()

# Definisi Edge Berbobot
edges_jawa = [
    ('Jakarta', 'Bandung', 270), ('Jakarta', 'Cirebon', 327),
    ('Bandung', 'Cirebon', 120), ('Bandung', 'Yogyakarta', 373),
    ('Cirebon', 'Semarang', 305), ('Cirebon', 'Yogyakarta', 210),
    ('Yogyakarta', 'Semarang', 109), ('Yogyakarta', 'Surakarta', 60),
    ('Semarang', 'Surakarta', 97), ('Semarang', 'Surabaya', 369),
    ('Surakarta', 'Surabaya', 370), ('Surabaya', 'Malang', 94)
]
G_jawa.add_weighted_edges_from(edges_jawa)

# Eksekusi BFS dari Bandung
source_jawa = 'Bandung'
bfs_edges_jawa = list(nx.bfs_edges(G_jawa, source=source_jawa))
nodes_visited_jawa = [source_jawa] + [v for u, v in bfs_edges_jawa]

print("--- Hasil BFS Graf Pulau Jawa ---")
print(f"Source: {source_jawa}")
print(f"Urutan Kunjungan: {nodes_visited_jawa}")