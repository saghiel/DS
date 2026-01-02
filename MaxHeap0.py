def hfy(a, n, i):
    b = i
    l = 2*i + 1
    r = 2*i + 2

    if l < n and a[l] > a[b]:
        b = l
    if r < n and a[r] > a[b]:
        b = r

    if b != i:
        a[i], a[b] = a[b], a[i]
        hfy(a, n, b)

def mxhp(z):
    q = len(z)
    for i in range(q//2 - 1, -1, -1):
        hfy(z, q, i)

x = [3, 9, 2, 1, 4, 5, 8]
mxhp(x)
print(x)