class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        count = 0
        mp = {i:[] for i in range(n)}
        for node, adj in edges:
            mp[node].append(adj)
            mp[adj].append(node)
        
        visited = set()

        def dfs(node):
            if node in visited:
                return
            
            visited.add(node)
            for adj in mp[node]:
                dfs(adj)
            
        for i in range(n):
            if i not in visited:
                dfs(i)
                count+=1
        
        return count