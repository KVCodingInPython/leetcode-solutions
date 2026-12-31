class Solution(object):
    def findCenter(self, edges):
        """
        :type edges: List[List[int]]
        :rtype: int
        """
        node_freq = {}
        for i in range(len(edges)):
            u = edges[i][0]
            v = edges[i][1]
            if u not in node_freq:
                node_freq[u] = 1
            else:
                node_freq[u] += 1
            
            if v not in node_freq:
                node_freq[v] = 1
            else:
                node_freq[v] += 1
            
        
        number_of_nodes = len(node_freq)
        
        for node in node_freq:
            if node_freq[node] == number_of_nodes - 1:
                return node
            
        return -1
        
