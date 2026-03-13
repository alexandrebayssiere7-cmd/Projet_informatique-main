from modules.nodes import node

class open_digraph_basics_mx:
    @property
    def get_inputs_ids(self):
        '''
        renvoie la liste des ids des noeud en input du graphe
        '''
        return self.inputs

    @property
    def get_outputs_ids(self):
        '''
        renvoie la liste des ids des noeud en output du graphe
        '''
        return self.outputs

    @property
    def get_id_node_map(self):
        '''
        renvoie un dictionnaire contenant tous les ids des noeuds associés aux noeuds du graphe
        '''
        return self.nodes

    @property
    def get_nodes(self):
        '''
        renvoie la liste de tous les noeuds du graphe
        '''
        return [self.nodes[j] for j in self.nodes]

    @property
    def get_node_ids(self):
        '''
        renvoie la liste de tous les ids des noeuds du graphe
        '''
        return [j for j in self.nodes]

    def get_nodes_by_id(self, id):
        '''
        id : int
        renvoie le noeud d'id id si il existe dans le graphe
        '''
        if id in self.nodes:
            return self.nodes[id]

    def get_nodes_by_ids(self, ids):
        '''
        ids : int list
        renvoie la liste des noeuds d'ids ids s'ils existent dans le graphe
        '''
        node_list = []
        for i in ids:
            if i in self.nodes:
                node_list.append(self.nodes[i])
        return node_list

    def set_input_ids(self, i):
        '''
        définie la liste d'ids des noeuds inputs du graphe à i
        '''
        self.inputs = i

    def set_output_ids(self, i):
        '''
        définie la liste d'ids des noeuds outputs du graphe à i
        '''
        self.outputs = i

    def add_input_id(self, i):
        ''''
        ajoute l'id i à la liste des inputs dans le graphe
        '''
        self.inputs.append(i)

    def add_output_id(self, i):
        '''
        ajoute l'id i à la liste des outputs dans le graphe
        '''
        self.outputs.append(i)

    @classmethod
    def empty(cls):
        '''
        crée et renvoie un graphe sans noeuds (vide)
        '''
        o1 = cls([], [], [])
        return o1

    def copy(self):
        '''
        copie le graphe, modifier la copie ne modifie pas l'original.
        '''

        return self.__class__(self.inputs.copy(), self.outputs.copy(), [x.copy() for x in self.get_nodes])

    def new_id(self):
        '''
        renvoie un id qui n'est pas utilisé dans le graphe (le plus petit possible >=0)
        '''
        r = False
        n = 0
        while(r == False):
            if n not in self.nodes:
                r = True
            else:
                n += 1
        return n
