class qu:
    def __init__(self):
        self.a = [0]*100
        self.f = 0
        self.r = -1

    def en(self, x):
        if self.r < 99:
            self.r += 1
            self.a[self.r] = x

    def de(self):
        if self.f <= self.r:
            z = self.a[self.f]
            self.f += 1
            return z
        return None

    def fr(self):
        if self.f <= self.r:
            return self.a[self.f]
        return None

    def em(self):
        return self.f > self.r


q = qu()
q.en(3)
q.en(7)
q.en(1)

print(q.de())
print(q.fr())