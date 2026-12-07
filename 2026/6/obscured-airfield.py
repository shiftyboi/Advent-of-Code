import sys


def distance_from(id : str, adjacency : dict[str,set[str]]):
    """
    Dijkstra's algorithm which returns the distance to every node from a starting point
    """
    visited = {}
    queue = {id: 0}

    while queue:
        queue = {k: v for k, v in sorted(queue.items(), key=lambda item: item[1])}
        node,dist = next(iter(queue.items()))
        queue.pop(node) # Remove item from queue

        visited[node] = dist

        for connection in adjacency[node]:
            if connection not in visited:
                queue[connection] = dist + 1

    return visited


with open(sys.argv[1]) as f:
    mappings = {line.split("-")[0]: set(line.split("-")[1].strip().split(",")) for line in f}
    adjacency = {}
    adjacency.update(mappings)

    for item in mappings.items(): # Dreadful
        for value in item[1]:
            if value in adjacency:
                adjacency[value].add(item[0])

            else:
                adjacency[value] = {item[0]}

def part1(adjacency):
    distance_sum = {}
    for node in adjacency:
        distance = distance_from(node, adjacency)
        for dist in distance.items():
            if dist[0] in distance_sum:
                distance_sum[dist[0]] += dist[1]
            else:
                distance_sum[dist[0]] = dist[1]



    return int(min(distance_sum.items(), key=lambda x: x[1])[0])

print(part1(adjacency))
