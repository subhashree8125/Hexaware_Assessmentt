"""
Task 3: Microservice deployment dependencies.

"""

from collections import deque


class DependencyGraph:
    def __init__(self):
        self.adjacency = {}

    def add_service(self, service):
        self.adjacency.setdefault(service, [])

    def add_dependency(self, before, after):
        
        self.add_service(before)
        self.add_service(after)
        if after not in self.adjacency[before]:
            self.adjacency[before].append(after)

    def bfs_deployment_order(self):
        
        indegree = {service: 0 for service in self.adjacency}

        for service in self.adjacency:
            for neighbour in self.adjacency[service]:
                indegree[neighbour] += 1

        ready = deque(
            service for service, degree in indegree.items() if degree == 0
        )
        order = []

        while ready:
            service = ready.popleft()
            order.append(service)

            for neighbour in self.adjacency[service]:
                indegree[neighbour] -= 1
                if indegree[neighbour] == 0:
                    ready.append(neighbour)

        if len(order) != len(self.adjacency):
            return None
        return order

    def dfs_deployment_order(self):
        unvisited, visiting, visited = 0, 1, 2
        state = {service: unvisited for service in self.adjacency}
        order = []

        def visit(service):
            if state[service] == visiting:
                return False
            if state[service] == visited:
                return True

            state[service] = visiting
            for neighbour in self.adjacency[service]:
                if not visit(neighbour):
                    return False

            state[service] = visited
            order.append(service)
            return True

        for service in self.adjacency:
            if state[service] == unvisited:
                if not visit(service):
                    return None

        order.reverse()
        return order

    def has_cycle(self):
        return self.bfs_deployment_order() is None


def build_sample_graph():
    graph = DependencyGraph()

    services = [
        "cart", "pricing", "inventory", "payment",
        "authentication", "notification", "shipping"
    ]
    for service in services:
        graph.add_service(service)

    graph.add_dependency("cart", "pricing")
    graph.add_dependency("pricing", "inventory")
    graph.add_dependency("cart", "payment")
    graph.add_dependency("authentication", "cart")
    graph.add_dependency("payment", "notification")
    graph.add_dependency("inventory", "shipping")

    return graph


def main():
    graph = build_sample_graph()

    print("TASK 3 - GRAPH DEPENDENCIES")
    print("\nAdjacency list:")
    for service, neighbours in graph.adjacency.items():
        print(f"{service}: {neighbours}")

    print("\nValid deployment order using BFS/Kahn:")
    print(graph.bfs_deployment_order())

    print("\nValid deployment order using DFS:")
    print(graph.dfs_deployment_order())

    print("\nCycle present?", graph.has_cycle())

    graph.add_dependency("shipping", "cart")
    print("After adding shipping -> cart, cycle present?", graph.has_cycle())
    print("Deployment order after adding cycle:", graph.bfs_deployment_order())


if __name__ == "__main__":
    main()
