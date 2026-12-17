from collections import deque


class ClaimApprovalGraph:
    def __init__(self):
        self.graph = {}

    def add_step(self, first, second):
        self.graph.setdefault(first, [])
        self.graph.setdefault(second, [])
        if second not in self.graph[first]:
            self.graph[first].append(second)

    def shortest_path(self, start, end):
        if start not in self.graph or end not in self.graph:
            return []

        queue = deque([[start]])
        visited = {start}

        while queue:
            path = queue.popleft()
            current = path[-1]
            if current == end:
                return path

            for next_stage in self.graph[current]:
                if next_stage not in visited:
                    visited.add(next_stage)
                    queue.append(path + [next_stage])
        return []

    def has_loop(self):
        visited = set()
        active = set()

        def visit(stage):
            if stage in active:
                return True
            if stage in visited:
                return False
            visited.add(stage)
            active.add(stage)

            for next_stage in self.graph[stage]:
                if visit(next_stage):
                    return True

            active.remove(stage)
            return False

        for stage in self.graph:
            if visit(stage):
                return True
        return False


def main():
    graph = ClaimApprovalGraph()
    graph.add_step("Registration", "Assessment")
    graph.add_step("Assessment", "Surveyor")
    graph.add_step("Surveyor", "Settlement")
    graph.add_step("Registration", "Review")
    graph.add_step("Review", "Settlement")

    print("CLAIM APPROVAL GRAPH")
    print("Shortest path:", graph.shortest_path("Registration", "Settlement"))
    print("Loop present:", graph.has_loop())

    graph.add_step("Settlement", "Assessment")
    print("Loop after adding Settlement -> Assessment:", graph.has_loop())
    print("Path in empty graph:", ClaimApprovalGraph().shortest_path("A", "B"))


if __name__ == "__main__":
    main()
