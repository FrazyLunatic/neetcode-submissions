
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


class Solution:
    def cloneGraph(self, node: Optional["Node"]) -> Optional["Node"]:
        if not node:                                   # Empty graph: nothing to copy
            return None

        otn = {}                                       # old node -> its copy (created ONCE, outside clone)

        def clone(node):
            if node in otn:                            # Already copied this one?
                return otn[node]                       # Reuse the copy (this stops the infinite loop)
            copy = Node(node.val)                      # Make a new node with the same value
            otn[node] = copy                           # Save it BEFORE visiting neighbors
            for nei in node.neighbors:                 # For each connection of the old node
                copy.neighbors.append(clone(nei))      # Copy that neighbor and link it
            return copy                                # Hand back the finished copy

        return clone(node)    