class nd:
    def __init__(self):
        self.c = {}
        self.e = False

class tr:
    def __init__(self):
        self.r = nd()

    def ad(self, w):
        x = self.r
        for k in w:
            if k not in x.c:
                x.c[k] = nd()
            x = x.c[k]
        x.e = True

    def fd(self, w):
        x = self.r
        for k in w:
            if k not in x.c:
                return False
            x = x.c[k]
        return x.e


t = tr()
t.ad("cat")
t.ad("car")
t.ad("dog")

print(t.fd("cat"))
print(t.fd("cap"))
print(t.fd("dog"))