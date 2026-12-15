A = 'a'
B = 'b'
C = 'c'

class Pont:
    x: float
    y: float


class Haromszog:
    a: Pont
    b: Pont
    c: Pont

    def hossz(self, oldal):
        if oldal == A:
            return abs(self.b - self.c)
        elif oldal == B:
            return abs(self.c - self.a)
        elif oldal == C:
            return abs(self.b - self.a)
        else:
            return -1

h = Haromszog(Pont(0, 0), Pont(4, 3), Pont(3, 2))
print(h.magassag(A))
