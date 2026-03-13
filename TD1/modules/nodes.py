class node:
    def __init__(self, identity, label, parents, children):
        '''
        identity: int; its unique id in the graph
        label: string;
        parents: int->int dict; maps a parent node's id to its multiplicity
        children: int->int dict; maps a child node's id to its multiplicity
        '''
        self.id = identity
        self.label = label
        self.parents = parents
        self.children = children

    def __str__(self):
        return "id: " + str(self.id) + ", label : " + self.label + ", parents : " + str(self.parents) + ", enfants : " + str(self.children)

    def __repr__(self):
        return "id: " + str(self.id) + ", label : " + self.label

    def copy(self):
        return node(self.id, self.label, self.parents.copy(), self.children.copy())

    @property
    def get_id(self):
        '''
        renvoi l'id du noeud
        '''
        return self.id

    @property
    def get_label(self):
        '''
        renvoie le nom du noeud
        '''
        return self.label

    @property
    def get_parents_ids(self):
        '''
        renvoie la liste des ids des parents du noeud
        '''
        return [j for j in self.parents]

    @property
    def get_children_ids(self):
        '''
        renvoie la liste des ids des enfants du noeud
        '''
        return [j for j in self.children]

    @property
    def get_parents(self):
        '''
        renvoie la liste des noeuds parents du noeud
        '''
        return self.parents

    @property
    def get_children(self):
        '''
        renvoie la liste des noeuds enfants du noeud
        '''
        return self.children

    def set_id(self, i):
        '''
        i : int: l'id a donner au noeud
        '''
        self.id = i

    def set_label(self, i: str):
        '''
        i : str : le nom à donner au noeud
        '''
        self.label = i

    def set_parent_ids(self, i):
        '''
        i : int dictionnaire représentant les parents.
        defini les parents du noeud.

        '''
        self.parents = i
    def set_children_ids(self, i):
        '''
        i : int dictionnaire représentant les enfants.
        defini les enfants du noeud.
        '''
        self.children = i
       

    def add_child_id(self, i):
        '''
        i : int 
        ajoute une liaison entre le parent (self) et son enfant (i)
        '''
        if i in self.children:
            self.children[i] += 1
        else:
            self.children[i] = 1

    def add_parent_id(self, i):
        '''
        i : int
        ajoute une liaison entre le parent(i) et son enfant (self)
        '''
        if i in self.parents:
            self.parents[i] += 1
        else:
            self.parents[i] = 1

    def remove_parent_once(self, i):
        """ 
        Supprime une arrete entre le noeud et le parent d'id i
        """
        self.parents[i] -= 1
        if self.parents[i] == 0:
            self.parents.pop(i, "n'existe pas")

    def remove_child_once(self, i):
        """
        Supprime une arrete entre le noeud et le fils d'id i
        """
        self.children[i] -= 1
        if self.children[i] == 0:
            self.children.pop(i, "n'existe pas")

    def remove_parent_id(self, i):
        """
        Supprime le parent d'id i
        """
        self.parents.pop(i, "n'existe pas")

    def remove_child_id(self, i):
        """
        Supprime le fils d'id i
        """
        self.children.pop(i, "n'existe pas")

    def indegree(self):
        '''
        renvoie le nombre de lien entrant dans le noeud
        '''
        return sum(self.parents.values())

    def outdegree(self):
        '''
        renvoie le nombre de lien sortant du noeud 
        '''
        return sum(self.children.values())

    def degree(self):
        '''
        renvoie le nombre de lien entrant et sortant du noeud
        '''
        return self.indegree() + self.outdegree()
