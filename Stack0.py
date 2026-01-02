class stk:
    def __init__(self):
        self.a = [0]*100
        self.t = -1

    def ps(self, x):
        if self.t < 99:
            self.t += 1
            self.a[self.t] = x

    def pp(self):
        if self.t >= 0:
            z = self.a[self.t]
            self.t -= 1
            return z
        return None

    def tp(self):
        if self.t >= 0:
            return self.a[self.t]
        return None

    def em(self):
        return self.t == -1


q = stk()
q.ps(5)
q.ps(9)
q.ps(2)

print(q.pp())
print(q.tp())