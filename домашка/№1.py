class Student:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.marks = []
    
    def get_full_name(self):
        return f'{self.name} {self.surname}'
    
    def add_mark(self, mark):
        if 0< mark <6:
           return self.marks.append(mark)
        else:
            return print('Некорректная оценка')

    
    def get_avarage_mark(self):
        if not self.marks:
            print(0)
        return sum(self.marks)/ len(self.marks)
    
student=Student("Иван", "Иванов")
print(student.get_full_name())
student.add_mark(4)
student.add_mark(5)
student.add_mark(3)
student.add_mark(4)
print(student.get_avarage_mark())