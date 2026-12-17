from collections import deque


def shortest_route(graph, start, destination):
    queue = deque([[start]])
    visited = [start]

    while queue:
        route = queue.popleft()
        current = route[-1]

        if current == destination:
            return route

        for next_hub in graph[current]:
            if next_hub not in visited:
                visited.append(next_hub)
                queue.append(route + [next_hub])

    return []


def reachable_hubs(graph, start):
    visited = []
    stack = [start]

    while stack:
        hub = stack.pop()

        if hub not in visited:
            visited.append(hub)
            for next_hub in reversed(graph[hub]):
                if next_hub not in visited:
                    stack.append(next_hub)

    return visited


def main():
    # Each connection shows a direct route from one hub to another.
    graph = {
        "CHN": ["BLR", "HYD"],
        "BLR": ["MUM", "CBE"],
        "MUM": ["DEL"],
        "DEL": ["KOC"],
        "HYD": ["DEL", "CBE"],
        "CBE": ["KOC"],
        "KOC": ["PUN"],
        "PUN": ["AMD"],
        "AMD": ["JAI"],
        "JAI": []
    }

    print("LOGISTICS HUB ROUTES")
    print("Adjacency list:")
    for hub in graph:
        print(hub, ":", graph[hub])

    print("Route with fewest hops from CHN to KOC:")
    print(shortest_route(graph, "CHN", "KOC"))

    print("Hubs reachable from central depot CHN:")
    print(reachable_hubs(graph, "CHN"))


if __name__ == "__main__":
    main()
