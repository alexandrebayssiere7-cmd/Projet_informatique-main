from modules.nodes import node
class open_digraph_topo_mx:
    @property
    def min_id(self):
        return min(self.nodes.keys())

    @property
    def max_id(self):
        return max(self.nodes.keys())

    def shift_indices(self, n):
        for i in range(len(self.inputs)):
            self.inputs[i] = self.inputs[i]+n
        for i in range(len(self.outputs)):
            self.outputs[i] = self.outputs[i]+n
        lnode = {}
        for x in self.nodes:
            prt = {}
            for y in self.nodes[x].get_parents:
                prt[y+n] = self.nodes[x].get_parents[y]
            cld = {}
            for y in self.nodes[x].get_children:
                cld[y+n] = self.nodes[x].get_children[y]
            lnode[x+n] = node(x+n, self.nodes[x].get_label, prt, cld)
        self.nodes = lnode

    def iparallel(self, g):
        g1 = g.copy()
        self.shift_indices(g1.max_id-self.min_id + 1)
        self.set_input_ids(self.inputs + g1.inputs)
        self.set_output_ids(self.outputs + g1.outputs)
        t = g1.nodes
        for x in t:
            self.nodes[x] = t[x]

    @classmethod
    def parallel(cls, g1, g2):
        if g1 == cls.empty():
            return g2
        elif g2 == cls.empty():
            return g1
        g3 = g1.copy()
        g4 = g2.copy()
        g3.iparallel(g4)
        return g3
    def icompose(self,f):
        f1 = f.copy()
        if len(self.inputs) != len(f.outputs):
            raise ValueError("impossible de faire la composition séquentielle")
        n = len(self.inputs)
        self.shift_indices(f1.max_id-self.min_id + 1)
        liste = f1.get_node_ids
        liste.sort()
        for i in liste:
            self.nodes[i] = f1.nodes[i]
        for i in range(n):
            self.add_edge(f1.outputs[i],self.inputs[i])
        self.set_input_ids(f1.inputs)
    @classmethod
    def compose(cls,g1,g2):
        if g1 == cls.empty():
            return g2
        elif g2 == cls.empty():
            return g1
        g3 = g1.copy()
        g4 = g2.copy()
        g3.icompose(g4)
        return g3
    @classmethod
    def identity(cls,n):
        r = [i for i in range(0,2*n)]
        resultat = cls.empty()
        for i in range(len(r)):
            resultat.add_node('',{},{},id=r[i])
        resultat.set_input_ids(r[:n])
        resultat.set_output_ids(r[n:])
        for i in range(len(resultat.get_inputs_ids)):
            resultat.add_edge(resultat.get_inputs_ids[i],resultat.get_outputs_ids[i])
        return resultat
    def connected_component(self):
        """
         renvoie le nombre de composantes connexes, et un dictionnaire
        qui associe `a chaque id de noeuds du graphe un int qui correspond `a une
        composante connexe.
        """
        cpt = 0
        dic = {}
        for i in self.nodes:
            if i  not in dic:
                dic[i] = cpt
                famille = self.nodes[i].get_children_ids + self.nodes[i].get_parents_ids
                while famille != []:
                    nouveau = []
                    for e in famille:
                        parent = self.nodes[e].get_parents_ids + self.nodes[e].get_children_ids
                        for x in parent:
                            if x not in dic and x not in famille and x not in nouveau:
                                nouveau.append(x)
                        dic[e] = cpt
                    famille = nouveau
                cpt+=1
        return cpt,dic
    
    def liste_connexe(self):
        """
        renvoie une
        liste d’open_digraphs, chacun correspondant `a une composante connexe du
        graphe de d´epart
        """
        cpt = 0
        liste = []
        dic = {}
        for i in self.nodes:
            if i  not in dic:
                input = []
                output = []
                noeud = []
                if i in self.inputs:
                    input.append(i)
                if i in self.outputs:
                    output.append(i)
                noeud.append(self.nodes[i])
                dic[i] = cpt
                famille = self.nodes[i].get_children_ids + self.nodes[i].get_parents_ids
                while famille != []:
                    nouveau = []
                    for e in famille:
                        if e in self.inputs:
                            input.append(e)
                        if e in self.outputs:
                            output.append(e)
                        noeud.append(self.nodes[e])
                        parent = self.nodes[e].get_parents_ids + self.nodes[e].get_children_ids
                        for x in parent:
                            if x not in dic and x not in famille and x not in nouveau:
                                nouveau.append(x)
                        dic[e] = cpt
                    famille = nouveau
                cpt+=1
                o1 = self.empty()
                o1.set_input_ids(input)
                o1.set_output_ids(output)
                o1.nodes = {node.id: node for node in noeud}
                liste.append(o1)
        return liste




               
    def topo(self,cy =True):
        '''
        Renvoie le tri topologique du graphe, et renvoie une erreur si le graphe est cyclique
        '''
        g = self.copy()
        resultat = []
        while (g.get_id_node_map != {}):
            asup = []
            for x in g.get_id_node_map:
                if g.get_id_node_map[x].get_parents == {}:
                    asup.append(x)
            if asup == [] and g != self.__class__.empty() and cy == True:
                raise ValueError("graphe cyclique")
            resultat.append(asup)
            g.remove_nodes_by_id(asup)
        return resultat

    def profondeur(self, id):
        ''' renvoie la profondeur du noeud donné dans le graphe'''
        for i in range(len(self.topo())):
            for j in range(len(self.topo()[i])):
                if self.topo()[i][j] == id:

                    return i

    def prof_graph(self):
        '''renvoie la profondeur du graphe'''
        return len(self.topo())-1

    def dist_max(self, u, v):
        ''' renvoie la distance maximum entre le noeud U et le noeud V'''
        tri = self.topo()
        dist = {}
        prev = {}
        trouve = False
        for i in range(len(tri)):
            for j in range(len(tri[i])):
                if tri[i][j] == v:
                    maxi = 0
                    for a in dist:
                        if maxi < dist[a]:
                            maxi = dist[a]
                            prev[v] = a
                    prevfinale = {}
                    for b in range(maxi+1):
                        prevfinale[v] = prev[v]
                        v = prev[v]
                    return (maxi, prevfinale)
                elif trouve == True:
                    noeud = self.get_nodes_by_id(tri[i][j])
                    for prt in noeud.get_parents:
                        maxi = 0
                        if prt in dist and dist[prt]+1 > maxi:
                            dist[tri[i][j]] = dist[prt]+1
                            maxi = dist[tri[i][j]]
                            prev[tri[i][j]] = prt

                elif tri[i][j] == u:
                    trouve = True
                    dist[u] = 0
    
    def djikstra(self,src, direction = None,tgt=None):
        Q = [src]
        dist = {src:0}
        prev = {}
        def f(x):
            return dist[x]
        while Q != []:
            u = min(Q,key = f)
            Q.remove(u)
            noeud = self.nodes[u]
            if direction == None:
                neighbours = noeud.get_parents_ids + noeud.get_children_ids
                
            elif direction == 1:
                neighbours = noeud.get_children_ids
            else:
                neighbours = noeud.get_parents_ids
            for v in neighbours:
                if v not in dist:
                    Q.append(v)
                if v not in dist or dist[v] > dist[u] + 1 :
                    dist[v] = dist[u]+1
                    prev[v] = u
        return dist,prev
    


