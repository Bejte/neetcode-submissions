class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        #visited = set()
        #mp = {i: [] for i in range(n)}
        #for node, adj in edges:
        #    mp[node].append(adj)
        #    mp[adj].append(node)
        #
        #def dfs(node, parent):
        #    if node in visited:
        #        return False
        #    
        #    visited.add(node)
        #    for adj in mp[node]:
        #        if adj == parent:
        #            continue
        #        if not dfs(adj, node):
        #            return False
        #    return True
        # 
        #return dfs(0, -1) and len(visited) == n

        visited = set()
        mp = {i:[] for i in range(n)}
        for node, adj in edges:
            mp[node].append(adj)
            mp[adj].append(node)
        q = deque()
        q.append([0,-1])
        visited.add(0)

        while q:
            curr,parent = q.popleft()

            for adj in mp[curr]:
                if adj == parent:
                    continue
                if adj in visited:
                    return False
                visited.add(adj)
                q.append([adj, curr])
        
        return len(visited) == n