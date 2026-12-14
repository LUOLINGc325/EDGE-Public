from math import factorial
def weights():
    a=[84**k*(factorial(192)//factorial(k)) for k in range(193)]
    return [(x<<56)//sum(a) for x in a]
if __name__=='__main__':
    print(*weights())
