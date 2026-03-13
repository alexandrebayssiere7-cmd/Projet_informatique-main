from modules.open_digraph import *
import inspect
import random
import time
random.seed(time.time())
"""Q2 : Print un graphe renvoie son adresse mémoire"""
n0 = node(0, '0', {}, {1: 1})
n1 = node(1, '1', {0: 1, 8: 1, 9: 1}, {2: 1, 3: 1})
n2 = node(2, '2', {1: 1}, {})
n3 = node(3, '3', {1: 1}, {})
n4 = node(4, '4', {}, {5: 1, 6: 1})
n5 = node(5, '5', {4: 1, 9: 1}, {})
n6 = node(6, '6', {4: 1}, {})
n7 = node(7, '7', {}, {})
n8 = node(8, '8', {}, {1: 1})
n9 = node(9, '9', {}, {1: 1, 5: 1})

o0 = open_digraph([0,4,7,8,9],[2,3,6,7],[n0,n1,n2,n3,n4,n5,n6,n7,n8,n9])
o0 = bool_circ.Adder(0)

o1 = bool_circ.Additionneur(1,30)
print(o1)
