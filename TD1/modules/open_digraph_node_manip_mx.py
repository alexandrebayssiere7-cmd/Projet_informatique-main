
from modules.nodes import node
import matrice
import random


class open_digraph_node_manip_mx:
    def add_edge(self, src, tgt):
        """
        Ajoute une arrête entre le noeud d'id src et tgt
        """
        self.nodes[src].add_child_id(tgt)
        self.nodes[tgt].add_parent_id(src)

    def add_edges(self, edges):
        """Ajoute une arrête entre les noeuds src et tgt contenus dans edges"""
        for i in edges:
            self.add_edge(i[0], i[1])

    def add_node(self, label='', parents=None, children=None, id=-1):
        """
        label : str : nom du nouveau noeud \n
        parents : dict int : dictionnaire des noeuds parents\n
        children : dict int : dictionnaire des noeuds enfants\n
        id : int  : optionnel, id voulu pour le noeud
        Ajoute un nouveau noeud à l'attribut nodes
        """
        if id != -1 and id not in self.nodes:
            i = id
        else:
            i = self.new_id()
        if parents == None:
            parents = {}

        if children == None:
            children = {}
        self.nodes[i] = node(i, label, parents, children)
        for id in self.nodes[i].get_parents:
            for rec in range(self.nodes[i].get_parents[id]):
                self.nodes[id].add_child_id(i)

        for id in self.nodes[i].get_children_ids:
            for rec in range(self.nodes[i].get_children[id]):
                self.nodes[id].add_parent_id(i)
        return i

    def remove_edge(self, src, tgt):
        """On supprime une arrête entre src et tgt"""
        self.nodes[src].remove_child_once(tgt)
        self.nodes[tgt].remove_parent_once(src)

    def remove_parallel_edges(self, src, tgt):
        """On supprime toutes les arretes entre src et tgt"""
        if src in self.nodes and tgt in self.nodes:
            self.nodes[src].remove_child_id(tgt)
            self.nodes[tgt].remove_parent_id(src)
            self.nodes[tgt].remove_child_id(src)
            self.nodes[src].remove_parent_id(tgt)

    def remove_node_by_id(self, id):
        """On supprime le noeud d'id 
        @param id"""
        for i in self.nodes:
            if i != id:
                self.remove_parallel_edges(i, id)
        if id in self.nodes:
            self.nodes.pop(id)
        a = []
        for i in self.inputs:
            if i != id:
                a.append(i)
        self.inputs = a
        a = []
        for i in self.outputs:
            if i != id:
                a.append(i)
        self.outputs = a

    def remove_edges(self, a):
        """on supprime les arretes entre tous les noeuds de a"""
        for i in a:
            self.remove_edge(i)

    def remove_several_parallel_edges(self, a):
        """
        On supprime toutes les arrêtes reliant les noeuds src et tgt passés en paramtètre
        """
        for i in a:
            self.remove_parallel_edges(i[0], i[1])

    def remove_nodes_by_id(self, a):
        """On supprime tous les noeuds contenus dans la liste en paramètre
        """
        for i in a:
            self.remove_node_by_id(i)

    def add_input_node(self, id):
        """Rajoute un noeud qui est un input du graphe"""
        i = self.add_node("", {}, {id: 1})
        a = []
        for j in self.get_inputs_ids:
            if j != id:
                a.append(j)
        b = []
        for j in self.get_outputs_ids:
            if j != id:
                b.append(j)
        self.set_input_ids(a)
        self.set_output_ids(b)
        self.add_input_id(i)
        self.assert_is_well_formed()

    def add_output_node(self, id):
        """rajoute un noeud qui est un output du graphe"""
        i = self.add_node("", {id: 1}, {})
        a = []
        for j in self.get_inputs_ids:
            if j != id:
                a.append(j)
        b = []
        for j in self.get_outputs_ids:
            if j != id:
                b.append(j)
        self.set_input_ids(a)
        self.set_output_ids(b)
        self.add_output_id(i)
        self.assert_is_well_formed()

    def noeud(self):
        '''
        renvoie un dictionnaire qui associe à l'id d'un noeud son numéro dans le graphe
        '''
        a = {}
        j = 0
        for i in self.nodes:
            a[i] = j
            j += 1
        return a

    def adjacency_matrix(self):
        '''
        renvoie la matrice d'adjacence associé au graphe en ignorant les inputs et outputs.
        '''
        taille = len(self.nodes)
        m = []
        for i in range(taille):
            m.append([0 for i in range(taille)])
            for j in range(taille):
                if self.nodes[i].id in self.nodes[j].get_parents:
                    m[i][j] += self.nodes[j].get_parents[self.nodes[i].get_id]

        return m

    def fusion_noeud(self, id1, id2, label=None):
        l = ""
        if label is not None:
            l = label
        else:
            l = self.nodes[id1].get_label
        new_parents = {}
        new_children = {}
        parents1 = self.nodes[id1].get_parents
        children1 = self.nodes[id1].get_children
        parents2 = self.nodes[id2].get_parents
        children2 = self.nodes[id2].get_children
        for i in parents1:
            if i != id2:
                if i in new_parents:
                    new_parents[i] += parents1[i]
                else:
                    new_parents[i] = parents1[i]
        for i in children1:
            if i != id2:
                if i in new_children:
                    new_children[i] += children1[i]
                else:
                    new_children[i] = children1[i]
        for i in parents2:
            if i != id1:
                if i in new_parents:
                    new_parents[i] += parents2[i]
                else:
                    new_parents[i] = parents2[i]
        for i in children2:
            if i != id1:
                if i in new_children:
                    new_children[i] += children2[i]
                else:
                    new_children[i] = children2[i]
        self.remove_nodes_by_id([id1, id2])
        return self.add_node(l, new_parents, new_children)
