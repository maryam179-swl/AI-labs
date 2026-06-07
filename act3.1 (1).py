class Node:
    

    def __init__(self, state, parent, actions, totalCost):
        self.state = state  # instance variable unique to each instance
        self.parent = parent
        self.actions = actions  # we are not saving actions themselves, only output state of those actions
        self.totalCost = totalCost


graph = {
    'A': Node('A', None, ['B', 'C', 'E'], None),
    'B': Node('B', None, ['A', 'D', 'E'], None),
    'C': Node('C', None, ['A', 'F', 'G'], None),
    'D': Node('D', None, ['B', 'E'], None),
    'E': Node('E', None, ['A', 'B', 'D'], None),
    'F': Node('F', None, ['C'], None),
    'G': Node('G', None, ['C'], None)
}

# Example of how to access node information:
#  print(graph['A'].state)
# print(graph['C'].actions)
# print(graph['E'].parent)