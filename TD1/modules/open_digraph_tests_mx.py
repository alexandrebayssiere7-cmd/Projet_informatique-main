from modules.nodes import node


class open_digraph_tests_mx:
    def is_well_formed(self):
        """
        Test si le graphe est correct
        """
        for i in self.inputs:

            if i not in self.nodes.keys():
                return False
            elif self.nodes[i].get_parents_ids != []:
                return False
            else:
                e = self.nodes[i].get_children_ids
                if len(e) != 1 or self.nodes[i].get_children[e[0]] != 1:
                    return False
        for i in self.outputs:
            if i not in self.nodes.keys():
                return False
            elif self.nodes[i].get_children_ids != []:
                return False
            else:
                e = self.nodes[i].get_parents_ids
                if len(e) != 1 or self.nodes[i].get_parents[e[0]] != 1:
                    return False
        for i in self.nodes:
            if i != self.nodes[i].get_id:
                return False
            for j in self.nodes[i].get_parents_ids:
                if i not in self.nodes[j].get_children_ids:
                    return False
                elif self.nodes[i].get_parents[j] != self.nodes[j].get_children[i]:
                    return False
            for j in self.nodes[i].get_children_ids:
                if i not in self.nodes[j].get_parents_ids:
                    return False
                elif self.nodes[i].get_children[j] != self.nodes[j].get_parents[i]:
                    return False

        return True

    def assert_is_well_formed(self):
        '''
        Renvoie l'exception MAUVAIS FORMAT si le graphe est mal formé
        '''
        if self.is_well_formed() == False:
            raise Exception("MAUVAIS FORMAT")

    def is_cyclic(self):
        '''
        teste si le graphe est cyclique ou non
        '''
        o2 = self.copy()
        
        while o2.nodes != {}:
            r = False
            nod = o2.nodes
            for i in nod:
                if nod[i].get_children == {}:
                    r = True
                    feuille = i
            if r == False:
                return True
            else:
                o2.remove_node_by_id(feuille)
        return False
