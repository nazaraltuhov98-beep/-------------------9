def pract1_1():
    n = int(input())
    a = []
    for i in range(n):
        r = list(map(int, input().split()))
        a.append(r)
    
    s = 0
    k = 0
    for i in range(n):
        for j in range(i + 1, n):
            if a[i][j] > 0:
                s += a[i][j]
                k += 1
    print(s)
    print(k)

def pract1_2():
    n = int(input())
    m = int(input())
    b = []
    for i in range(n):
        r = list(map(int, input().split()))
        b.append(r)
    
    for i in range(n):
        mx = max(b[i])
        mn = min(b[i])
        imx = b[i].index(mx)
        imn = b[i].index(mn)
        b[i][0], b[i][imx] = b[i][imx], b[i][0]
        b[i][-1], b[i][imn] = b[i][imn], b[i][-1]
    
    for r in b:
        print(*r)

def pract2_1():
    n = int(input())
    a = []
    for i in range(n):
        r = list(map(int, input().split()))
        a.append(r)
    
    s = sum(a[0])
    f = True
    
    for i in range(n):
        if sum(a[i]) != s:
            f = False
            break
    
    for j in range(n):
        c = 0
        for i in range(n):
            c += a[i][j]
        if c != s:
            f = False
            break
    
    print(f)

def pract2_2():
    n = int(input())
    a = []
    for i in range(n):
        r = list(map(int, input().split()))
        a.append(r)
    
    for i in range(n):
        a[i][0], a[i][-1] = a[i][-1], a[i][0]
    
    for r in a:
        print(*r)

def pract3_1():
    n = int(input())
    a = []
    for i in range(n):
        r = list(map(int, input().split()))
        a.append(r)
    
    f = True
    for i in range(n):
        for j in range(i + 1, n):
            if a[i][j] != a[j][i]:
                f = False
                break
        if not f:
            break
    print(f)

def pract3_2():
    n = int(input())
    m = int(input())
    a = []
    for i in range(n):
        r = list(map(float, input().split()))
        a.append(r)
    
    mx = a[0][0]
    im = 0
    jm = 0
    for i in range(n):
        for j in range(m):
            if a[i][j] > mx:
                mx = a[i][j]
                im = i
                jm = j
    
    a[0], a[im] = a[im], a[0]
    for i in range(n):
        a[i][0], a[i][jm] = a[i][jm], a[i][0]
    
    for r in a:
        print(*r)

def pract4_1():
    n = int(input())
    m = int(input())
    a = []
    for i in range(n):
        r = list(map(int, input().split()))
        a.append(r)
    
    sm = [sum(r) for r in a]
    imx = sm.index(max(sm))
    imn = sm.index(min(sm))
    
    print(*a[imx])
    print(sm[imx])
    print(*a[imn])
    print(sm[imn])

def pract4_2():
    n = int(input())
    a = []
    for i in range(n):
        r = list(map(int, input().split()))
        a.append(r)
    
    for i in range(n):
        for j in range(n):
            if a[i][j] < 0:
                a[i][j] = 0
            elif a[i][j] > 0:
                a[i][j] = 1
    
    for i in range(n):
        for j in range(i + 1):
            print(a[i][j], end=' ')
        print()

def pract5_1():
    n = int(input())
    m = int(input())
    a = []
    for i in range(n):
        r = list(map(int, input().split()))
        a.append(r)
    
    for i in range(n):
        a[i].sort()
    
    for r in a:
        print(*r)

def pract5_2():
    n = int(input())
    m = int(input())
    a = []
    for i in range(n):
        r = list(map(float, input().split()))
        a.append(r)
    
    for i in range(n):
        mn = min(a[i])
        if mn % 2 == 0:
            a[i][a[i].index(mn)] = 0
        else:
            a[i][a[i].index(mn)] = 1
    
    for r in a:
        print(*r)

def pract6_1():
    n = int(input())
    a = []
    for i in range(n):
        r = list(map(int, input().split()))
        a.append(r)
    
    rm = [max(r) for r in a]
    cm = []
    for j in range(n):
        c = [a[i][j] for i in range(n)]
        cm.append(min(c))
    
    print(*rm)
    print(*cm)

def pract6_2():
    n = int(input())
    a = []
    for i in range(n):
        r = list(map(float, input().split()))
        a.append(r)
    
    mx = a[0][0]
    im = 0
    jm = 0
    for i in range(n):
        if a[i][i] > mx:
            mx = a[i][i]
            im = i
            jm = i
        if a[i][n-1-i] > mx:
            mx = a[i][n-1-i]
            im = i
            jm = n-1-i
    
    c = n // 2
    a[im][jm], a[c][c] = a[c][c], a[im][jm]
    
    for r in a:
        print(*r)

def pract7_1():
    n = int(input())
    v = list(map(int, input().split()))
    
    a = [[0] * n for _ in range(n)]
    k = 0
    for i in range(n):
        for j in range(i, n):
            a[i][j] = v[k]
            a[j][i] = v[k]
            k += 1
    
    for r in a:
        print(*r)

def pract7_2():
    n = int(input())
    a = []
    for i in range(n):
        r = list(map(float, input().split()))
        a.append(r)
    
    d = [a[i][i] for i in range(n)]
    t = sum(d)
    
    for i in range(n):
        if i % 2 == 1:
            for j in range(n):
                a[i][j] /= t
    
    for r in a:
        print(*r)

def pract8_1():
    n = int(input())
    a = []
    for i in range(n):
        r = list(map(float, input().split()))
        a.append(r)
    k = int(input())
    
    d = a[k][k]
    for j in range(n):
        a[k][j] /= d
    
    for r in a:
        print(*r)

def pract8_2():
    n = int(input())
    a = []
    for i in range(n):
        r = list(map(int, input().split()))
        a.append(r)
    
    b = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            b[j][i] = a[i][j]
    
    for r in b:
        print(*r)

def pract9_1():
    n = int(input())
    a = []
    for i in range(n):
        r = list(map(int, input().split()))
        a.append(r)
    k = int(input())
    
    m = -10**9
    c = 0
    for i in range(n):
        for j in range(n):
            if a[i][j] % k == 0:
                c += 1
                if a[i][j] > m:
                    m = a[i][j]
    
    print(c)
    print(m)

def pract9_2():
    n = int(input())
    a = []
    for i in range(n):
        r = list(map(float, input().split()))
        a.append(r)
    
    mx = abs(a[0][0])
    im = 0
    jm = 0
    for i in range(n):
        for j in range(n):
            if abs(a[i][j]) > mx:
                mx = abs(a[i][j])
                im = i
                jm = j
    
    b = []
    for i in range(n):
        if i == im:
            continue
        r = []
        for j in range(n):
            if j == jm:
                continue
            r.append(a[i][j])
        b.append(r)
    
    for r in b:
        print(*r)

def pract10_1():
    n = int(input())
    m = int(input())
    a = []
    for i in range(n):
        r = list(map(int, input().split()))
        a.append(r)
    
    mx = -10**9
    for i in range(n):
        inc = True
        dec = True
        for j in range(1, m):
            if a[i][j] < a[i][j-1]:
                inc = False
            if a[i][j] > a[i][j-1]:
                dec = False
        if inc or dec:
            cmx = max(a[i])
            if cmx > mx:
                mx = cmx
    print(mx)

def pract10_2():
    n = int(input())
    m = int(input())
    d = []
    for i in range(n):
        r = list(map(int, input().split()))
        d.append(r)
    k = int(input())
    
    for i in range(m):
        for j in range(i + 1, m):
            if d[k][i] > d[k][j]:
                for t in range(n):
                    d[t][i], d[t][j] = d[t][j], d[t][i]
    
    for r in d:
        print(*r)

def pract11_1():
    n = int(input())
    a = []
    for i in range(n):
        r = list(map(float, input().split()))
        a.append(r)
    
    mn = a[0][0]
    im = 0
    for i in range(n):
        for j in range(n):
            if a[i][j] < mn:
                mn = a[i][j]
                im = i
    
    s = sum(a[im])
    print(s)

def pract11_2():
    n = int(input())
    m = int(input())
    a = []
    for i in range(n):
        r = list(map(int, input().split()))
        a.append(r)
    
    mp = 10**9
    jm = -1
    for j in range(m):
        f = True
        p = 1
        for i in range(n):
            if abs(a[i][j]) > 10:
                f = False
                break
            p *= a[i][j]
        if f and p < mp:
            mp = p
            jm = j
    
    if jm > 0:
        for i in range(n):
            a[i][jm], a[i][jm-1] = a[i][jm-1], a[i][jm]
    
    for r in a:
        print(*r)

def pract12_1():
    n = int(input())
    a = []
    for i in range(n):
        r = list(map(int, input().split()))
        a.append(r)
    
    for k in range(n):
        f = True
        for i in range(n):
            if a[k][i] != a[i][k]:
                f = False
                break
        if f:
            print(k)

def pract12_2():
    n = int(input())
    m = int(input())
    a = []
    for i in range(n):
        r = list(map(float, input().split()))
        a.append(r)
    
    for i in range(n-1):
        for j in range(m):
            a[i][j] -= a[-1][j]
    
    for r in a:
        print(*r)

def pract13_1():
    n = int(input())
    m = int(input())
    a = []
    for i in range(n):
        r = list(map(int, input().split()))
        a.append(r)
    
    for i in range(0, n, 2):
        mn = min(a[i])
        print(mn)

def pract13_2():
    n = int(input())
    m = int(input())
    a = []
    for i in range(n):
        r = list(map(int, input().split()))
        a.append(r)
    
    mx = a[0][0]
    imx = 0
    jmx = 0
    mn = a[0][0]
    imn = 0
    jmn = 0
    for i in range(n):
        for j in range(m):
            if a[i][j] > mx:
                mx = a[i][j]
                imx = i
                jmx = j
            if a[i][j] < mn:
                mn = a[i][j]
                imn = i
                jmn = j
    
    a[imx][jmx], a[imn][jmn] = a[imn][jmn], a[imx][jmx]
    
    for r in a:
        print(*r)

def pract14_1():
    n = int(input())
    a = []
    for i in range(n):
        r = list(map(int, input().split()))
        a.append(r)
    m = int(input())
    
    md = a[0][0]
    im = 0
    for i in range(n):
        if a[i][i] > md:
            md = a[i][i]
            im = i
    
    a[im], a[m] = a[m], a[im]
    
    for r in a:
        print(*r)

def pract14_2():
    n = int(input())
    a = [[0] * n for _ in range(n)]
    
    i, j = 0, 0
    di, dj = 0, 1
    for k in range(1, n*n + 1):
        a[i][j] = k
        if i + di < 0 or i + di >= n or j + dj < 0 or j + dj >= n or a[i+di][j+dj] != 0:
            di, dj = dj, -di
        i += di
        j += dj
    
    for r in a:
        print(*r)

def pract15_1():
    n = int(input())
    m = int(input())
    r = []
    for i in range(n):
        row = list(map(int, input().split()))
        r.append(row)
    c = int(input())
    d = int(input())
    
    for i in range(n):
        if c in r[i]:
            for j in range(m):
                r[i][j] *= d
    
    for row in r:
        print(*row)

def pract15_2():
    n = int(input())
    m = int(input())
    a = []
    for i in range(n):
        r = list(map(int, input().split()))
        a.append(r)
    
    ms = -1
    im = -1
    for i in range(n):
        f = True
        s = 0
        for j in range(m):
            if a[i][j] % 2 == 0:
                f = False
                break
            s += abs(a[i][j])
        if f and s > ms:
            ms = s
            im = i
    
    if im != -1:
        print(*a[im])
    else:
        print(-1)

pract1_1()
