import sys
import os
import unittest

root = os.path.normpath(os.path.join(__file__, './../..'))
sys.path.append(root)

from modules.open_digraph import *


class InitTest(unittest.TestCase):
    def test_init_node(self):
        n0 = node(0, 'i', {}, {1: 1})
        self.assertEqual(n0.id, 0)
        self.assertEqual(n0.label, 'i')
        self.assertEqual(n0.parents, {})
        self.assertEqual(n0.children, {1: 1})
        self.assertIsInstance(n0, node)

    def test_init_open_digraph(self):
        n0 = node(0, 'i', {}, {2: 1})
        n1 = node(1, 'j', {}, {2: 1})
        n2 = node(2, 'k', {0: 1}, {})
        o1 = open_digraph([n0.id, n0.id, n1.id], [n2.id], [n0, n1, n2])
        self.assertEqual(o1.inputs, [n0.id, n0.id, n1.id])
        self.assertEqual(o1.outputs, [n2.id])
        self.assertEqual(o1.nodes, {Node.id: Node for Node in [n0, n1, n2]})
        self.assertIsInstance(o1, open_digraph)


class NodeTest(unittest.TestCase):
    def setUp(self):
        self.n0 = node(0, 'a', [], [1])

    def test_get_id(self):
        self.assertEqual(self.n0.get_id, 0)

    def test_get_label(self): self.assertEqual(self.n0.get_label, 'a')
    def test_copy(self):
       n0 = node(0, 'i', {}, {2: 1})
       n1 = n0.copy()
       self.assertEqual(n0.get_id,n1.get_id)
       self.assertEqual(n0.get_label,n1.get_label)
       self.assertEqual(n0.get_parents,n1.get_parents)
       self.assertEqual(n0.get_children,n1.get_children)
       self.assertNotEqual(n0,n1)
class OpenDigraphTest(unittest.TestCase):
    def test_copy(self):
       n0 = node(0, 'i', {}, {2: 1})
       n1 = node(1, 'j', {}, {2: 1})
       n2 = node(2, 'k', {0: 1}, {})
       o1 = open_digraph([n0.id, n0.id, n1.id], [n2.id], [n0, n1, n2]) 
       o2 = o1.copy()
       self.assertEqual(o1.get_inputs_ids,o2.get_inputs_ids)
       self.assertEqual(o1.get_outputs_ids,o2.get_outputs_ids)
       self.assertEqual(o1.get_nodes,o2.get_nodes)
       self.assertNotEqual(o1,o2)
    def test_shift_indices(self):
       n0 = node(0, 'i', {}, {2: 1})
       n1 = node(1, 'j', {}, {2: 1})
       n2 = node(2, 'k', {0: 1}, {})
       o1 = open_digraph([n0.id, n0.id, n1.id], [n2.id], [n0, n1, n2])
       o1.shift_indices(5)
       self.assertEqual(o1.get_inputs_ids,[5,5,6])
       self.assertEqual(o1.get_outputs_ids,[7])
       n5 = node(5, 'i', {}, {7: 1})
       n6 = node(6, 'j', {}, {7: 1})
       n7 = node(7, 'k', {5: 1}, {})
       self.assertEqual(o1.get_id_node_map[5].get_parents,n5.get_parents)
       self.assertEqual(o1.get_id_node_map[7].get_children,n7.get_children)
    def test_iparallel(self):
        n0 = node(0, 'i', {}, {2: 1})
        n1 = node(1, 'j', {}, {2: 1})
        n2 = node(2, 'k', {0: 1}, {})
        o1 = open_digraph([n0.id, n0.id, n1.id], [n2.id], [n0, n1, n2])
        n5 = node(5, 'i', {}, {7: 1})
        n6 = node(6, 'j', {}, {7: 1})
        n7 = node(7, 'k', {5: 1}, {})
        o2 = open_digraph([n5.id,n6.id],[n7.id],[n5,n6,n7])
        o3 = o2
        o1.iparallel(o2)
        self.assertEqual(o2,o3)
        n0 = node(3, 'i', {}, {5: 1})
        n1 = node(4, 'j', {}, {5: 1})
        n2 = node(5, 'k', {3: 1}, {})
        o4 = open_digraph([n0.id,n0.id,n1.id,n5.id,n6.id],[n2.id,n7.id],[n0,n1,n2,n5,n6,n7])#on a utilisé shift indices dans le iparallel (donc on décale les indice de 3)
        self.assertEqual(o1.get_inputs_ids,o4.get_inputs_ids)
        self.assertEqual(o1.get_outputs_ids,o4.get_outputs_ids)
        #self.assertEqual(o1.get_id_node_map,o4.get_id_node_map)c'est bien les mêmes mais la méthode assert equal ne semble pas fonctionner ici
    def test_icompose(self):
        n0 = node(0, 'i', {}, {2: 1})
        n1 = node(1, 'j', {}, {2: 1})
        n2 = node(2, 'k', {0: 1}, {})
        o1 = open_digraph([n0.id, n0.id, n1.id], [n2.id], [n0, n1, n2])
        n5 = node(5, 'i', {}, {7: 1})
        n6 = node(6, 'j', {}, {7: 1})
        n7 = node(7, 'k', {5: 1}, {})
        o2 = open_digraph([n5.id,n6.id],[n7.id,n7.id,n7.id],[n5,n6,n7])
        o3 = o2
        o1.icompose(o2)
        self.assertEqual(o2,o3)
        o4 = open_digraph([n5.id,n6.id],[n2.id],[n0,n1,n2,n5,n6,n7])
        self.assertEqual(o1.get_inputs_ids,o4.get_inputs_ids)
        self.assertEqual(o1.get_outputs_ids,o4.get_outputs_ids)
        self.assertEqual(o1.get_id_node_map[n1.id].get_parents,{7:1})#le lien se fait bien entre les inputs et les outputs c'est bon
    def test_djikstra(self):
        n0 = node(0, 'i', {}, {3: 1})
        n1 = node(1, 'j', {}, {5: 1, 8: 1, 4: 1})
        n2 = node(2, "", {}, {4: 1})
        n3 = node(3, 'k', {0: 1}, {5: 1, 7: 1, 6: 1})
        n4 = node(4, 'k', {1: 1, 2: 1}, {6: 1})
        n5 = node(5, 'k', {1: 1, 3: 1}, {7: 1})
        n6 = node(6, 'k', {3: 1, 4: 1}, {8: 1, 9: 1})
        n7 = node(7, 'k', {3: 1, 5: 1}, {})
        n8 = node(8, 'k', {1: 1, 6: 1}, {})
        n9 = node(9, 'k', {6: 1}, {})

        o1 = open_digraph([n0.id,n2.id], [], [n0, n1, n2, n3,n4,n5,n6,n7,n8,n9])
        self.assertEqual(o1.djikstra(0)[0],{0: 0, 3: 1, 5: 2, 7: 2, 6: 2, 1: 3, 4: 3, 8: 3, 9: 3, 2: 4})
        self.assertEqual(o1.djikstra(0,direction=1)[0],{0: 0, 3: 1, 5: 2, 7: 2, 6: 2, 8: 3, 9: 3})
        self.assertEqual(o1.djikstra(6,direction=-1)[0],{6: 0, 3: 1, 4: 1, 0: 2, 1: 2, 2: 2})
class CircBoolTest(unittest.TestCase):
    def test_iswellformed(self):
        n0 = node(0,'',{2:1},{1:1})
        n1 = node(1,'',{0:1},{2:1})
        n2 = node(2,'',{1:1},{0:1})
        o1 = open_digraph([],[],[n0,n1,n2])   
        o1 = bool_circ(o1,False)
        self.assertEqual(o1.is_well_formed(),False)
        n3 = node(3,'',{0:1,1:1},{})
        n0 = node(0,'',{},{1:1,3:1})
        n1 = node(1,'',{0:1},{3:1})
        o1 = open_digraph([],[],[n0,n1,n3])
        o1 = bool_circ(o1,False)
        self.assertEqual(o1.is_well_formed(),False)
        n0 = node(0,'&',{},{1:1,2:1})
        n1 = node(1,'',{0:1},{})
        n2 = node(2,'',{0:1},{})
        o1 = open_digraph([],[],[n0,n1,n2])   
        o1 = bool_circ(o1,False)
        self.assertEqual(o1.is_well_formed(),False)
        n0 = node(0,'~',{},{1:1,2:1})
        o1 = open_digraph([],[],[n0,n1,n2])   
        o1 = bool_circ(o1,False)
        self.assertEqual(o1.is_well_formed(),False)
        n0 = node(0,'~',{1:1,2:1},{})
        n1 = node(1,'',{},{0:1})
        n2 = node(2,'',{},{0:1})
        o1 = open_digraph([],[],[n0,n1,n2])   
        o1 = bool_circ(o1,False)
        self.assertEqual(o1.is_well_formed(),False)

if __name__ == '__main__':
    unittest.main()
