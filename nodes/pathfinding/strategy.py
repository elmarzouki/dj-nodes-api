from abc import ABC, abstractmethod
from collections import deque

class PathFindingStrategy(ABC):
    @abstractmethod
    def find_path(self, from_node, to_node):
        raise NotImplementedError

class BFSStrategy(PathFindingStrategy):
    def find_path(self, from_node, to_node):
        visited = set()
        queue = deque([[from_node]])
        while queue:
            path = queue.popleft()
            node = path[-1]
            if node == to_node:
                return [n.name for n in path]
            if node in visited:
                continue
            visited.add(node)
            for edge in node.from_edges.all():
                queue.append(path + [edge.to_node])
        return None
