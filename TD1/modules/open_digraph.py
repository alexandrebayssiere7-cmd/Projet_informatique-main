import matrice
import random
import os
import math
from modules.nodes import node
from modules.open_digraph_basics_mx import open_digraph_basics_mx
from modules.open_digraph_tests_mx import open_digraph_tests_mx
from modules.open_digraph_node_manip_mx import open_digraph_node_manip_mx
from modules.open_digraph_topo_mx import open_digraph_topo_mx
from modules.open_digraph_dot_mx import open_digraph_dot_mx


def graph_from_adjency_matrix(m):
    '''
    m : list de list de int: 
    renvoie le graphe associé à la matrice d'adjacence m
    '''
    n = len(m)
    a = [node(i, "", {}, {}) for i in range(n)]
    for i in range(n):
        for j in range(n):
            if m[i][j] != 0:
                for z in range(m[i][j]):
                    a[i].add_child_id(j)
                    a[j].add_parent_id(i)
    return open_digraph([], [], a)


# for open directed graph
class open_digraph(open_digraph_basics_mx, open_digraph_tests_mx, open_digraph_node_manip_mx, open_digraph_topo_mx, open_digraph_dot_mx):
    def __init__(self, inputs, outputs, nodes):
        '''
        inputs: int list; the ids of the input nodes
        outputs: int list; the ids of the output nodes
        nodes: node iter;
        '''

        self.inputs = inputs
        self.outputs = outputs
        # self.nodes: <int,node> dict
        self.nodes = {node.id: node for node in nodes}
        # self.assert_is_well_formed()

    def __str__(self):
        s = "inputs : " + str(self.inputs) + \
            ", outputs : " + str(self.outputs) + "\n"
        for i in self.nodes:
            s = s + str(self.nodes[i]) + "\n"
        return s

    def __repr__(self):
        s = "inputs : " + str(self.inputs) + \
            ", outputs : " + str(self.outputs) + "\n"
        for i in self.nodes:
            s = s + repr(self.nodes[i]) + "\n"
        return s

    @classmethod
    def random(cls, n, bound, inputs=0, outputs=0, form="free"):
        '''
        n : int : nombre de noeud\n
        bound : int : nombre de lien maximum entre deux noeuds\n
        inputs : int : nombre d'entrée désiré\n
        outputs : int : nombre de sortie désiré\n
        form : str : peut prendre les formes free/DAG/oriented/loop-free/undirected/loop-free undirected\n
        si free crée une matrice sans restriction\n
        si DAG crée un graphe dirigé acyclique\n
        si oriented crée un graphe orienté\n
        si loop-free meme chose que free mais la diagonale est nulle\n
        si undirected renvoie un graphe non-dirigé\n

        '''
        if form == "free":
            m = matrice.random_int_matrix(n, bound, null_diag=False)
        elif form == "DAG":
            m = matrice.random_triangular_int_matrix(n, bound)
        elif form == "oriented":
            m = matrice.random_oriented_int_matrix(n, bound)
        elif form == "loop-free":
            m = matrice.random_int_matrix(n, bound, null_diag=True)
        elif form == "undirected":
            m = matrice.random_symetric_int_matrix(n, bound)
        elif form == "loop-free undirected":
            m = matrice.random_symetric_int_matrix(n, bound, null_diag=True)
        o1 = graph_from_adjency_matrix(m)
        i = []
        o = []
        for a in range(inputs):
            i.append(random.randint(0, n-1))
        for a in range(outputs):
            o.append(random.randint(0, n-1))
        o1.set_input_ids(i)
        o1.set_output_ids(o)
        return o1


class bool_circ(open_digraph):
    def __init__(self, graphe, val=True):
        self.inputs = graphe.get_inputs_ids
        self.outputs = graphe.get_outputs_ids
        self.nodes = graphe.get_id_node_map
        if val == True and not self.is_well_formed():
            raise ValueError("Mauvais graphe")
    @property
    def get_id_node_map(self):
        return super().get_id_node_map

    def copy(self):
        g = open_digraph(self.inputs, self.outputs, self.get_nodes)
        return self.__class__(g.copy(), val=False)

    @classmethod
    def empty(cls):
        return cls(open_digraph([], [], []), val=False)

    def is_well_formed(self):
        '''
        teste que le circuit booléen soit bien formé
        '''
        o1 = self.copy()
        test = True
        if o1.is_cyclic():
            return False
        else:

            for i in self.nodes:
                if self.nodes[i].get_label == "":
                    if self.nodes[i].indegree() != 1:
                        test = False
                elif self.nodes[i].get_label == "&":
                    if self.nodes[i].outdegree() != 1:
                        test = False
                elif self.nodes[i].get_label == "|":
                    if self.nodes[i].outdegree() != 1:
                        test = False
                elif self.nodes[i].get_label == "~":
                    if self.nodes[i].outdegree() != 1:
                        test = False
                    if self.nodes[i].indegree() != 1:
                        test = False
                elif self.nodes[i].get_label == "1":
                    if self.nodes[i].outdegree() != 1:
                        test = False
                    if self.nodes[i].indegree() != 0:
                        test = False
                elif self.nodes[i].get_label == "0":
                    if self.nodes[i].outdegree() != 1:
                        test = False
                    if self.nodes[i].indegree() != 0:
                        test = False

        return test

    def save_as_dot_file(self, path, verbose=True):
        return super().save_as_dot_file(path, verbose)

    def copies(self,id0,id):
        label=self.nodes[id0].get_label

        if self.nodes[id].get_children=={}:
            e = self.add_node(label,{},{})
            self.add_output_id(e)
        
        child=self.nodes[id].get_children_ids.copy()
        self.remove_node_by_id(id0)
        self.remove_node_by_id(id)
        if label=="0":
            for i in child:
                d = self.add_node('0',{},{i:1})
        elif label=="1":
            
            for i in child:
                d= self.add_node('1',{},{i:1})

    def porteNON(self,id0,id):
        child=self.nodes[id].get_children_ids.copy()


        if self.nodes[id0].get_label=="0":
            self.nodes[id0].set_label("1")
        elif self.nodes[id0].get_label == "1":
            self.nodes[id0].set_label("0")
        for i in child:
            self.nodes[id0].add_child_id(i)
        self.remove_node_by_id(id)

    def porteET(self,id0,id):
        child = self.nodes[id].get_children_ids.copy()
        parent = self.nodes[id].get_parents.copy()
        if self.nodes[id0].get_label=="0":
            for i in child:
                self.nodes[id0].add_child_id(i)
                self.nodes[i].add_parent_id(id0)
            for i in parent:
                if i!=id0:
                    self.add_node("",{i:1},{})
            self.remove_node_by_id(id)
        elif self.nodes[id0].get_label=="1":
            self.remove_node_by_id(id0)

    def porteOU(self,id0,id,cpt):
        child = self.nodes[id].get_children_ids.copy()
        parent = self.nodes[id].get_parents.copy()

        if self.nodes[id0].get_label == "1":
            for i in child:
                self.nodes[id0].add_child_id(i)
                self.nodes[i].add_parent_id(id0)
            for i in parent:
                if i!=id0:
                    self.add_node("",{i:1},{})
            self.remove_node_by_id(id)
        elif self.nodes[id0].get_label == "0":
            self.remove_node_by_id(id0)
    def porteOUEX(self,id0,id):
        if self.nodes[id0].get_label == "0":
            self.remove_node_by_id(id0)
        elif self.nodes[id0].get_label=="1":
            self.remove_node_by_id(id0)
            child=self.nodes[id].get_children.copy()

            newid=self.add_node("~",{id:1},child)
            self.nodes[id].set_children_ids({newid:1})

            for i in child:
                self.nodes[i].remove_parent_id(id)
    def eltneutre(self,id,cpt):
        if self.nodes[id].get_label=="|" or self.nodes[id].get_label=="^":

            self.nodes[id].set_label("0")
            return True
        elif self.nodes[id].get_label=="&":
            self.nodes[id].set_label="1"
            return True
        else:
            return False
    def asoXor(self,id0,id):
        for i in self.nodes[id0].get_parents:
            self.nodes[id].add_parent_id(i)
            self.nodes[i].add_child_id(id)
        self.remove_node_by_id(id0)

    def asoCopie(self, id0, id):
        for i in self.nodes[id0].get_children:
            self.nodes[id].add_child_id(i)
            self.nodes[i].add_parent_id(id)
        self.remove_node_by_id(id0)
    def invoXor(self,id0,id):
        if self.nodes[id0].get_parent[id]%2==0:
            self.remove_parallel_edges(id0,id)
        else:
            for i in range(self.nodes[id0].get_parent[id]-1):
                self.remove_edge(id,id0)
    def effacement(self,id):
        child=self.nodes[id].get_children
        for i in child:
            self.remove_node_by_id(i)
        self.remove_node_by_id(id)





    
    @classmethod
    def parse_parentheses(cls, *args):
        g = bool_circ((open_digraph([], [], [])), False)

        for s in args:

            s2 = ""
            current_node = g.add_node("", {}, {})
            g.add_output_id(current_node)

            for i in s:
                if i == "(":
                    n = g.get_nodes_by_id(current_node)
                    n.set_label(n.get_label + s2)
                    newid = g.new_id()
                    current_node = g.add_node("", {}, {current_node: 1}, newid)
                    n.add_parent_id(newid)

                    s2 = ""
                elif i == ")":
                    n = g.get_nodes_by_id(current_node)
                    n.set_label(n.get_label + s2)
                    current_node = n.get_children_ids[0]
                    s2 = ""
                else:
                    s2 += i

        visited = {}
        for i in g.nodes.copy():
            if not g.nodes[i].get_label in ["&", "|", "^", "~", "0", "1"]:
                if not (g.nodes[i].get_label in visited):
                    visited[g.nodes[i].get_label] = i
                else:
                    lab = g.nodes[i].get_label
                    print(visited[lab])
                    visited[lab] = g.fusion_noeud(visited[lab], i, lab)
        for i in visited:
            g.nodes[visited[i]].set_label("")
            g.add_input_id(visited[i])

        return g, visited.keys()
    @classmethod
    def adder0(cls):
            """Donne le circuit booléen avec comme graphe, le graphe représentant le circuit pour l'addition de 2 registres
            de taille 1 avec une retenue"""
            id = 0
            i0 = node(-1, "", {}, {})
            i1 = node(-2, "", {}, {})
            i2 = node(-3, "", {}, {})
            c0 = node(id, "", {}, {id + 2: 1, id + 5: 1})
            c1 = node(id + 1, "", {}, {id + 2: 1, id + 5: 1})
            n1 = node(id + 2, "^", {id: 1, id + 1: 1}, {id + 3: 1})
            c3 = node(id + 3, "", {id + 2: 1}, {id + 6: 1, id + 7: 1})
            c2 = node(id + 4, "", {}, {id + 6: 1, id + 7: 1})
            n2 = node(id + 5, "&", {id: 1, id + 1: 1}, {id + 8: 1})
            n3 = node(id + 6, "&", {id + 3: 1, id + 4: 1}, {id + 8: 1})
            n4 = node(id + 7, "^", {id + 3: 1, id + 4: 1}, {})
            n5 = node(id + 8, "|", {id + 5: 1, id + 6: 1}, {})
            o0 = node(id + 9, "", {}, {})
            o1 = node(id + 10, "", {}, {})
            G = open_digraph([i0.get_id, i1.get_id, i2.get_id], [id + 9, id + 10],
                             [i0, i1, c0, c1, c2, c3, n1, n2, i2, n3, n4, n5, o0, o1])
            G.add_edge(i0.get_id, id)
            G.add_edge(i1.get_id, id + 1)
            G.add_edge(i2.get_id, id + 4)
            G.add_edge(id + 8, id + 9)
            G.add_edge(id + 7, id + 10)
            id0, id1 = G.get_outputs_ids[0], G.get_outputs_ids[1]

            for id in G.get_outputs_ids:
                if G.get_nodes_by_ids(G.get_nodes_by_id(id).get_parents_ids)[0].get_label == "|":
                    id0 = id
                else:
                    id1 = id
            G.set_output_ids([id0, id1])

            return bool_circ(G,False)

    @classmethod
    def Adder(cls, n):
            """Renvoie le circuit booléen de l'addition de 2 registres avec comme argument la puissance de 2 correspondant
            à la taille de ces registres avec une retenue"""
            if n == 0:
                return cls.adder0()
            else:
                G1 = open_digraph.identity(2 ** n)
                G2 = cls.Adder(n - 1)
                G2 = cls.parallel(G2,G1)

                G3 = bool_circ.Adder(n - 1)
                G4 = open_digraph.identity(2 ** (n - 1))
                G4 = cls.parallel(G4,G3)
                G4 = cls.compose(G4,G2)
                inputs = G4.get_inputs_ids
                i1 = inputs[0:2 ** (n - 1)]
                i2 = inputs[2 ** (n - 1):2 ** (n)]
                i3 = inputs[2 ** n:3 * (2 ** (n - 1))]
                i4 = inputs[3 * (2 ** (n - 1)):2 ** (n + 1)]
                c = inputs[2 ** (n + 1)]
                if not isinstance(i1, list):
                    i1 = list(i1)
                if not isinstance(i2, list):
                    i2 = list(i2)
                if not isinstance(i3, list):
                    i3 = list(i3)
                if not isinstance(i4, list):
                    i4 = list(i4)
                if not isinstance(c, list):
                    c = [c]
                L = i1 + i3 + i2 + i4 + c
                G4.set_input_ids(L)

                return bool_circ(G4,False)

    @classmethod
    def half_adder(cls, n):
            """Effecute l'addition de 2 registres de taille 2**n sans retenu (l'addition classique)"""
            B = cls.Adder(n)
            B.get_nodes_by_id(B.get_inputs_ids[len(B.get_inputs_ids) - 1]).set_label("0")
            return B
    @classmethod
    def random_bool_circ(cls, n, input, output):
        if input < 1 or output < 1:
            raise ValueError("pas assez de noeud input et/ou output (min 1)")
        g = open_digraph.random(n, 1, form="DAG")
        resultat = bool_circ(g, False)
        operateur = ["&", "|"]
        nouveau = []
        for i in resultat.nodes:
            parent = resultat.nodes[i].get_parents_ids
            enfant = resultat.nodes[i].get_children_ids
            if parent == []:
                resultat.add_input_id(i)
            if enfant == []:
                resultat.add_output_id(i)
            if len(parent) == 1 and len(enfant) == 1:
                resultat.nodes[i].set_label("~")
            elif len(parent) > 1 and len(enfant) == 1:
                resultat.nodes[i].set_label(operateur[random.randint(0, 1)])
            elif len(parent) > 1 and len(enfant) > 1:
                nouveau.append(i)
        while len(resultat.inputs) < input:
            i = resultat.get_node_ids[random.randint(
                0, len(resultat.get_node_ids)-1)]
            resultat.add_input_id(i)
        while len(resultat.outputs) < output:
            i = resultat.get_node_ids[random.randint(
                0, len(resultat.get_node_ids)-1)]
            resultat.add_output_id(i)
        while len(resultat.inputs) > input:
            i = resultat.get_inputs_ids[random.randint(
                0, len(resultat.get_inputs_ids)-1)]
            j = resultat.get_inputs_ids[random.randint(
                0, len(resultat.get_inputs_ids)-1)]
            while i == j:  # on s'assure de prendre deux noeuds différents
                j = resultat.get_inputs_ids[random.randint(
                    0, len(resultat.get_inputs_ids)-1)]
            k = resultat.add_node('', {}, {i: 1, j: 1})
            resultat.add_input_id(k)
            resultat.inputs.remove(i)
            resultat.inputs.remove(j)
        while len(resultat.outputs) > output:
            i = resultat.get_outputs_ids[random.randint(
                0, len(resultat.get_outputs_ids)-1)]
            j = resultat.get_outputs_ids[random.randint(
                0, len(resultat.get_outputs_ids)-1)]
            while i == j:  # on s'assure de prendre deux noeuds différents
                j = resultat.get_outputs_ids[random.randint(
                    0, len(resultat.get_outputs_ids)-1)]
            k = resultat.add_node('', {i: 1, j: 1})
            resultat.add_outputs_id(k)
            resultat.outputs.remove(i)
            resultat.outputs.remove(j)
        for i in nouveau:
            id = resultat.add_node(operateur[random.randint(
                0, 1)], resultat.nodes[i].get_parents, {i: 1})
            for y in parent:
                resultat.remove_parallel_edges(y, i)
            resultat.nodes[i].set_parent_ids({id: 1})
        return resultat


    @classmethod
    def registre(cls, i, n=8):
        binary = bin(i)[2:]
        while len(binary) < n:
            binary = "0"+binary
        b = bool_circ(open_digraph.empty())
        for i in binary:
            newid = b.add_node(i)
            idfils = b.add_node("", {newid: 1}, {})
            b.add_output_id(idfils)

        return b
    def evaluate(self):
        cpt =0
        while(len(self.topo())>1):
            self.display(str(cpt))
            noeud = self.topo(cy = False)[0].copy()
            for i in noeud:
                cpt+=1
                if (i in self.nodes):
                    child = self.nodes[i].get_children_ids.copy()
                    if self.nodes[i].get_label == "|" or self.nodes[i].get_label == "^" or self.nodes[i].get_label == "&":
                        self.eltneutre(i,cpt)
                    else:
                        for child2 in child:
                            if self.nodes[child2].get_label == "":
                                print("testCopie",cpt)
                                self.copies(i,child2)
                            elif self.nodes[child2].get_label == "~":
                                print("testNon",cpt)
                                self.porteNON(i,child2)
                            elif self.nodes[child2].get_label == "&":
                                print("testET",cpt)
                                self.porteET(i,child2)
                            elif self.nodes[child2].get_label == "|":
                                print("testOU",cpt)
                                self.porteOU(i,child2,cpt)
                            elif self.nodes[child2].get_label == "^":
                                print("testOUEX",cpt)
                                self.porteOUEX(i,child2)
                
    @classmethod
    def Additionneur(cls,n1,n2):
        maxi = max(n1,n2)

        bit1 = len(bin(abs(maxi))[2:])
        leng=0
        while len(bin(maxi))-1>pow(2,leng):
            leng+=1
        input1 = cls.registre(n1,2**leng)
        input2 = cls.registre(n2,2**leng)
        inp = cls.parallel(input2,input1)
        d = inp.add_node("0",{},{}) #on crée la retenue
        inp.add_output_id(d)
        inp.outputs.sort()
        adder = cls.Adder(leng)
        add = cls.compose(adder,inp)
        
        add.display("add")
        add.evaluate()
        return add