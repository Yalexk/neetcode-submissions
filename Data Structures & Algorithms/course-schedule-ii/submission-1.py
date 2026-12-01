class Node:
    def __init__(self, value):
        self.val = value
        self.prereqs = []

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph_map = {} # map values to graph nodes

        # make a graph
        for course, prereq in prerequisites:
            if not graph_map.get(course):
                graph_map[course] = Node(course)
            
            if not graph_map.get(prereq):
                graph_map[prereq] = Node(prereq)
            
            graph_map[course].prereqs.append(graph_map[prereq])

        def dfs(node):
            if node in visiting: return True 
            if node in visited: return False

            visiting.add(node)

            for prereq in node.prereqs:
                if dfs(prereq): return True
            
            visiting.remove(node)
            visited.add(node)

            res.append(node.val)
            return False


        visited, visiting, res = set(), set(), []
        for i in range(numCourses):
            if graph_map.get(i):
                if dfs(graph_map[i]):
                    return []
            else:
                res.append(i)
        
        return res
        


