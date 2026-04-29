import networkx as nx

# Inisialisasi Graph
G_eropa = nx.Graph()

# Definisi Edge Berbobot
edges_eropa = [
    ('Oradea', 'Zerind', 71), ('Oradea', 'Sibiu', 151), ('Zerind', 'Arad', 75),
    ('Arad', 'Sibiu', 140), ('Arad', 'Timisoara', 118), ('Timisoara', 'Lugoj', 111),
    ('Lugoj', 'Mehadia', 70), ('Mehadia', 'Drobeta', 75), ('Drobeta', 'Craiova', 120),
    ('Craiova', 'Rimnicu Vilcea', 146), ('Craiova', 'Pitesti', 138),
    ('Sibiu', 'Fagaras', 99), ('Sibiu', 'Rimnicu Vilcea', 80),
    ('Rimnicu Vilcea', 'Pitesti', 97), ('Fagaras', 'Bucharest', 211),
    ('Pitesti', 'Bucharest', 101), ('Bucharest', 'Giurgiu', 90),
    ('Bucharest', 'Urziceni', 85), ('Urziceni', 'Hirsova', 98),
    ('Urziceni', 'Vaslui', 142), ('Hirsova', 'Eforie', 86),
    ('Vaslui', 'Iasi', 92), ('Iasi', 'Neamt', 87)
]
G_eropa.add_weighted_edges_from(edges_eropa)

# Eksekusi BFS dari Arad
source_eropa = 'Arad'
bfs_edges = list(nx.bfs_edges(G_eropa, source=source_eropa))
nodes_visited = [source_eropa] + [v for u, v in bfs_edges]

print("--- Hasil BFS Graf Eropa ---")
print(f"Source: {source_eropa}")
print(f"Urutan Kunjungan: {nodes_visited}")