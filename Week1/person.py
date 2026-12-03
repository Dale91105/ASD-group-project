class Person:

    def __init__(self, name, age):
        self.__name = name
        self.__age = age

    def display(self):
        print("Name: " + self.__name)
        print("Age: " + str(self.__age))
    
class lecturer(Person):
    def __init__(self, name, age, ID):
        super().__init__(name, age)
        self.__ID = ID

    def display(self):
        super().display()
        print("ID: " + self.__ID)

    

P = Person("Peter Miller", 30)
P.display()
S = lecturer("John King", 45 , "j-king")
S.display()