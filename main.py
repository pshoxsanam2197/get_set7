
# 7-m
class University:
    def __init__(self, name, students_count):
        self.name = name
        self.__students_count = students_count

    @property
    def studnets_count(self):
        return self.__students_count

    @studnets_count.setter
    def students_count(self,new_students_count):
        self.__students_count = new_students_count

u1 = University('TATU', 12000)
res = u1.students_count
print(res)

u1.students_count = 15000
print(u1.students_count)
