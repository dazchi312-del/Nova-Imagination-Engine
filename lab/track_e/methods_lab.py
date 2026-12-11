class Lab:
    def instance(self):
        return self

    @classmethod
    def kind(cls):
        return cls.__name__

    @staticmethod
    def add(a, b):
        return a + b
lab = Lab()
print(lab.instance() is lab)
print(Lab.kind())
print(lab.kind())
print(Lab.add(2, 3))
print(lab.add(2, 3))