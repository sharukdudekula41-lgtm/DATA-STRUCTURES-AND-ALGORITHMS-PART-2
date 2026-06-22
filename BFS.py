import collections
Class graph:
    def_init_(self,gdict=None):
if gdict is None:
    gdict = {}
   Self.gdict = gdict

def bfs(graph,startnode):
    seen,queue = set([Startnode]),collections.deque([Startnode])
    While queue:
      vertex = queue.popleft()
    marked(vertex)
    for node in graph[vetex];
         if node not in seen:
             seen.add(node)
             queue.append(node)

def marked(n):
    print(n)
