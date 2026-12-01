import sys, networkx as nx
G = nx.from_graph6_bytes(sys.argv[1].encode())
D = dict(nx.all_pairs_shortest_path_length(G))
e33 = [sum(1 for x, y in G.edges() if D[u][x] == 3 and D[u][y] == 3) for u in G]
print('   max e33 =', max(e33), ' girth', nx.girth(G), 'diam', nx.diameter(G), 'W', nx.wiener_index(G))
