import random
random.seed(0)
def random_int_list(n,bound):
    return [random.randint(0,bound) for i in range(n)]

def random_int_matrix(n,bound,null_diag=True):
    if null_diag == False:
        return [random_int_list(n,bound) for i in range(n)]
    else:
        return [[ random.randint(0,bound) if i!=j else 0 for i in range(n)] for j in range(n)]

def random_symetric_int_matrix(n,bound,null_diag=True):
    e =[[0]*n for i in range(n)]
    if null_diag== True:
        for i in range(n):
            for j in range(n):
                if i!=j:
                    tmp = random.randint(0,bound)
                    e[i][j] = tmp
                    e[j][i] = tmp
    else:
        for i in range(n):
            for j in range(n):
                tmp = random.randint(0,bound)
                e[i][j] = tmp
                e[j][i] = tmp
    return e
def random_oriented_int_matrix(n,bound,null_diag=True):
    e =[[0]*n for i in range(n)]
    if null_diag == True:
        for i in range(n):
            for j in range(n):
                al = random.randint(0,1)
                if i == j:
                    e[i][j] = 0
                elif al == 0:
                    e[i][j] = random.randint(0,bound)
                    e[j][i] = 0
                else:
                    e[j][i] = random.randint(0,bound)
                    e[i][j] = 0
            
    else:
        for i in range(n):
            for j in range(n):
                al = random.randint(0,1)
                if al == 0:
                    e[i][j] = random.randint(0,bound)
                    e[j][i] = 0
                else:
                    e[j][i] = random.randint(0,bound)
                    e[i][j] = 0
            
    return e
def random_triangular_int_matrix(n,bound,null_diag=True):
    e =[[0]*n for i in range(n)]
    if null_diag == True:
        for i in range(n):
            for j in range(n):
                if i<j:
                    e[i][j] = random.randint(0,bound)
    else:
        for i in range(n):
            for j in range(n):
                if i<=j:
                    e[i][j] = random.randint(0,bound)
    return e

def pr(r):
    for i in range(len(r)):
        print(r[i])

