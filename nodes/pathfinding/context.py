class PathFinder:
    def __init__(self, strategy):
        self.strategy = strategy

    def find_path(self, from_node, to_node):
        return self.strategy.find_path(from_node, to_node)
