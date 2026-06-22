Class graph:

  def_init_(self,gdict=None):
      if gdict is None:
        gdict = {}
       self.gdict = gdict

     def edges(self):
        return self.find edges()

        def findedges(self):
            edgename = []
            for vrtx in self.gdict:
                for nxtvrtx in self.gdict[vrtx];
                    if {nxvrtx, vrtx} not in edgename:
                        edgename.append({vrtx,nxtvrtx})
                return edgename
        graph_elements = {"a":["b","c"],
                           "b:["a","d"],
                           "c":["a","d"],
                           "d":["e"]
                           "e":["d"]
        }   
     
       g = graph(graph_elements)
       print(g.edges())