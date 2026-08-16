"""
3559. Number of Ways to Assign Edge Weights II
HARD
There is an undirected tree with n nodes labeled from 1 to n, rooted at node 1. The tree is represented by a 2D integer array edges of length n - 1, where edges[i] = [ui, vi] indicates that there is an edge between nodes ui and vi.

Initially, all edges have a weight of 0. You must assign each edge a weight of either 1 or 2.

The cost of a path between any two nodes u and v is the total weight of all edges in the path connecting them.

You are given a 2D integer array queries. For each queries[i] = [ui, vi], determine the number of ways to assign weights to edges in the path such that the cost of the path between ui and vi is odd.

Return an array answer, where answer[i] is the number of valid assignments for queries[i].

Since the answer may be large, apply modulo 109 + 7 to each answer[i].

Note: For each query, disregard all edges not in the path between node ui and vi.

 
Example 1:
Input: edges = [[1,2]], queries = [[1,1],[1,2]]
Output: [0,1]

Explanation:
Query [1,1]: The path from Node 1 to itself consists of no edges, so the cost is 0. Thus, the number of valid assignments is 0.
Query [1,2]: The path from Node 1 to Node 2 consists of one edge (1 → 2). Assigning weight 1 makes the cost odd, while 2 makes it even. Thus, the number of valid assignments is 1.

Example 2:
Input: edges = [[1,2],[1,3],[3,4],[3,5]], queries = [[1,4],[3,4],[2,5]]
Output: [2,1,4]

Explanation:
Query [1,4]: The path from Node 1 to Node 4 consists of two edges (1 → 3 and 3 → 4). Assigning weights (1,2) or (2,1) results in an odd cost. Thus, the number of valid assignments is 2.
Query [3,4]: The path from Node 3 to Node 4 consists of one edge (3 → 4). Assigning weight 1 makes the cost odd, while 2 makes it even. Thus, the number of valid assignments is 1.
Query [2,5]: The path from Node 2 to Node 5 consists of three edges (2 → 1, 1 → 3, and 3 → 5). Assigning (1,2,2), (2,1,2), (2,2,1), or (1,1,1) makes the cost odd. Thus, the number of valid assignments is 4.
 
Constraints:
2 <= n <= 10^5
edges.length == n - 1
edges[i] == [ui, vi]
1 <= queries.length <= 10^5
queries[i] == [ui, vi]
1 <= ui, vi <= n
edges represents a valid tree.
"""

# We can use the same approach here but for each query we have to check for n that leads to be N^2 time complexity for n = 10^5 which is very less efficient so I am going to use the LCA (lowest common ansister)
# LCA => it stands for lowest common ansister suppose i have a node at level 1 and another node at level 5 so the common ansister will be the node from where i can go to the both node examples
"""
            1
        2       3  # 3 has the left 4 and right 5 as the child 
            4       5
    here 2 is at the level 1 and 5 is at level 2 we can go to each node from 1 which is from level 0
"""

class Solution:
    def assignEdgeWeights(self,edges,queries):
        # we have to return the odd assignment for each queary and return as the answer of list
        # creating the adjency map for the undirected tree nodes
        adj = {}
        for u,v in edges:
            if u in adj:
                adj[u].append(v)
            else:
                adj[u] = [v]

            if v in adj:
                adj[v].append(u)
            else:
                adj[v] = [u]
        # now creating the lca means finding each node -> [level,parent]
        node_level_parent = {}
        # we are going to use the BFS 
        queue = deque()

