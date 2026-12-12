class Explorer:
    def instance_method(self):
        print(self)
    @classmethod
    def class_method(cls):
        print(cls)
    @staticmethod
    def static_method():
        print("No automatic argument")
explorer = Explorer()
explorer.instance_method()
Explorer.class_method()
Explorer.static_method()
print(type(explorer))
print(type(Explorer))
print(type(explorer) is Explorer)
print(explorer is Explorer)