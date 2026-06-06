class Student:
   '_schoolName' = 'ABC school'  
    def __init__(self, name, age):
        self._name=name
    def __display(self): 
        print('This is private method.')

std = Student("Anoushka", 25)
print(std.__schoolName)