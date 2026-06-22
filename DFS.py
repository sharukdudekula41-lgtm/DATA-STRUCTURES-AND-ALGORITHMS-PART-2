class graph:
    def_init_(self,gdict=None):
    if gdict is None:
        gdict = {}
      self.gdict = gdict

  def dfs(graph,start,visited = None):
       if visited is None:
            Visited = set()
        Visited.add(start)
        print(start)
       for next in graph[start]-visited:
           dfs(graph,next,visited)
        return visited

    gdict= {"a":set(["b","c"]),
            "b":set(["a","d"]),
            "c":set(["a","d"]), 
            "d":set(["e"]),
            "e":set(["a"]),
              }

dfs(gdict,'a')