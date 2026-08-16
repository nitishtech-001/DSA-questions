"""
3558. Number of Ways to Assign Edge Weights I
Medium 

There is an undirected tree with n nodes labeled from 1 to n, rooted at node 1. The tree is represented by a 2D integer array edges of length n - 1, where edges[i] = [ui, vi] indicates that there is an edge between nodes ui and vi.

Initially, all edges have a weight of 0. You must assign each edge a weight of either 1 or 2.

The cost of a path between any two nodes u and v is the total weight of all edges in the path connecting them.

Select any one node x at the maximum depth. Return the number of ways to assign edge weights in the path from node 1 to x such that its total cost is odd.

Since the answer may be large, return it modulo 109 + 7.

Note: Ignore all edges not in the path from node 1 to x.

 

Example 1:
Input: edges = [[1,2]]
Output: 1

Explanation:
The path from Node 1 to Node 2 consists of one edge (1 → 2).
Assigning weight 1 makes the cost odd, while 2 makes it even. Thus, the number of valid assignments is 1.

Example 2:
Input: edges = [[1,2],[1,3],[3,4],[3,5]]
Output: 2

Explanation:
The maximum depth is 2, with nodes 4 and 5 at the same depth. Either node can be selected for processing.
For example, the path from Node 1 to Node 4 consists of two edges (1 → 3 and 3 → 4).
Assigning weights (1,2) or (2,1) results in an odd cost. Thus, the number of valid assignments is 2.
 

Constraints:
2 <= n <= 105
edges.length == n - 1
edges[i] == [ui, vi]
1 <= ui, vi <= n
edges represents a valid tree.
"""
### Approach
# create a adjancy list for the unorder map list
# then find the depth of the unorder list
# then return the 2**(d-1)  where d is the depth of the unordered graph
# this return value is the number of ways we can archive the odd as the total weight of node

class Solution:
    def get_height(self,adj,node,parent):
        height = 0

       
        for nabr in adj[node]:
            if nabr == parent:
                continue
                
            height = max(height,self.get_height(adj,nabr,node)+1)

        return height

    def power(self,base,exp):
        m = 10**9+7

        if exp == 0:
            return 1

        # finding the half power mean d//2
        half = base**(exp//2)
        res = (half*half) % m

        if exp% 2 != 0 :
            res = (res*base)% m
        return res

    def assignEdgeWeights(self, edges):
        # creating a adjency matrix
        adj = {}
        for u,v in edges:
            if u not in adj:
                adj[u] = [v]
            else:
                adj[u].append(v)

            if v not in adj:
                adj[v] = [u]
            else:
                adj[v].append(u)

        d = self.get_height(adj,edges[0][0],-1)
        print(d)
        print(self.power(2,d-1))

obj = Solution()
obj.assignEdgeWeights([[2,3],[1,2]])







