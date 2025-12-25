n = 27
 
m = list([' ' for _ in range(n)] for _ in range(n))
m[0] = ['*' for _ in range(n)]
z = 0
for a in range(n//2-1):
    for _ in range(2):
        for c in range(n-z-z):
            print(a,c,z)
            m[c+z][z] = '*'
            m[n-1-z][c+z] = '*'
    z+=2
z = 0
for a in range(n//4):
    z+=2
    for _ in range(2):
        for c in range(n-z-z+1):
            print(a,c,z)
            m[z][c+z+1] = '*'
            m[c+z][n-1-z+2] = '*'
for i in m:
    print(*i)