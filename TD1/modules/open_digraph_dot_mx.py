import os
import platform
import time
import webbrowser


class open_digraph_dot_mx:
    def save_as_dot_file(self, path, verbose=True):
        '''
        path: str: le nom du fichier à créer / modifier.
        verbose : bool: si true affiche l'id et le label du noeud.
        sauvegarde un graphe au format .dot
        '''
        with open(path + "graph.dot", "w") as f:
            f.write("digraph G { ")

            if verbose:
                for i in self.nodes:
                    f.write(str(self.nodes[i].get_id) +
                            f' [label="{self.nodes[i].get_label}" shape="circle" ];\n')
                    if i in self.outputs:
                        f.write("n"+str(self.nodes[i].get_id) +
                                f' [label="{""}" width="0.1" shape="none"];\n')
                    if i in self.inputs:
                        f.write("n"+str(self.nodes[i].get_id) +
                                f' [label="{""}" width="0.2" shape="circle"];\n')

            else:
                for i in self.nodes:
                    f.write(str(self.nodes[i].get_id) +
                            f' [label="{self.nodes[i].get_id}" ];\n')
            for i in self.nodes:
                if i in self.outputs:
                    f.write(
                        f"{self.nodes[i].get_id} -> n{self.nodes[i].get_id};\n")
                if i in self.inputs:
                    f.write(
                        f"n{self.nodes[i].get_id} -> {self.nodes[i].get_id};\n")
                for j in self.nodes[i].get_children:
                    for x in range(self.nodes[i].get_children[j]):
                        f.write(f"{self.nodes[i].get_id} -> {j};\n")
            f.write("}")

    @classmethod
    def from_dot_file(cls, fichier):
        '''
        fichier : un fichier existant au format .dot
        lit un fichier .dot et crée le graphe qui lui correspond.
        '''
        o1 = cls.empty()
        with open(fichier, "r") as f:
            n = True
            for readline in f:
                line = readline.strip()
                line = line.split()
                if line == ['}']:
                    return o1
                if line[1][0] == "[":
                    o1.add_node(label=line[1][8:-3], id=int(line[0][1:]))
                elif line[1] == "->":
                    for z in range(0, len(line)-1, 2):
                        if int(line[z][1:]) not in o1.nodes:
                            n = o1.add_node(id=int(line[z][1:]))
                    if int(line[-1][1:-1]) not in o1.nodes:
                        n = o1.add_node(id=int(line[-1][1:-1]))
                    for a in range(0, len(line)-3, 2):
                        o1.add_edge(int(line[a][1:]), int(line[a+2][1:]))
                    o1.add_edge(int(line[-3][1:]), int(line[-1][1:-1]))

    def display(self,path="test", verbose=False):
        """permet de visiualiser un graphe 

        Args:
            verbose (bool, optional): A DECRIRE. Defaults to False.
        """
        self.save_as_dot_file("TD1")
        commande = f"dot -Tpdf TD1graph.dot -o "+ path+".pdf"

        os.system(commande)
        if platform.system() == "Darwin":
            os.system("open "+path+".pdf")
        elif platform.system() == "Windows":
            os.system("start "+path+".pdf")

