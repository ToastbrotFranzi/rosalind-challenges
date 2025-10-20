from pathlib import Path


path = Path("rosalind_tree.txt")

with open(path) as file:
    data = file.read().split("\n")

n = int(data[0])
adjency_list = data[1:]

adjency_list_clean = {}
for line in adjency_list:
    if line.strip():
        a, b = map(int, line.split())
        if a not in adjency_list_clean:
            adjency_list_clean[a] = []
        if b not in adjency_list_clean:
            adjency_list_clean[b] = []
        adjency_list_clean[a].append(b)
        adjency_list_clean[b].append(a)


def count_connected_components(n, adjacency_list):
    visited = set()
    components = 0

    def dfs(node):
        """Depth-first search to mark all nodes in a component."""
        visited.add(node)
        if node in adjacency_list:
            for neighbor in adjacency_list[node]:
                if neighbor not in visited:
                    dfs(neighbor)

    # Visit each unvisited node and count components
    for node in range(1, n + 1):
        if node not in visited:
            dfs(node)
            components += 1

    return components


if __name__ == "__main__":

    count_components = count_connected_components(n, adjency_list_clean)
    minimum_edges = count_components - 1
    print(minimum_edges)
