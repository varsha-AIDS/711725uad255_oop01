class DescribeMixin:
    def describe(self):
        return f"{type(self).__name__}({', '.join(f'{key}={value!r}' for key, value in vars(self).items())})"


class Person:
    def __init__(self, name):
        self.name = name


class Point(DescribeMixin):
    def __init__(self, x, y):
        self.x = x
        self.y = y


class Student(Person, DescribeMixin):
    def __init__(self, name, marks):
        super().__init__(name)
        self.marks = marks


print(Point(2, 3).describe())
print(Student("Asha", 91).describe())