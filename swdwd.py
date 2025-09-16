class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        print(f"Name: {self.name}, Age: {self.age}")

class Student(Person):
    def __init__(self, name, age):
        super().__init__(name, age)
        self.marks = {}

    def add_marks(self,subject ,score):
        if subject in self.marks:
            self.marks[subject] = score
            print(f"Updated {subject} = {score}")
        else:
            self.marks[subject] = score
            print(f"Added {subject} = {score}")

    def display_marks(self):
        if not self.marks:
            print("No marks to display.")
        else:
            print("Marks:")
            for subject, score in self.marks.items():
                print(f"{subject} = {score}")

    def average(self):
        if not self.marks:
            return 0
        return sum(self.marks.values()) / len(self.marks)

Studentt = Student("A", 30)
Studentt.display_info()
Studentt.add_marks("Math", 70)
Studentt.add_marks("Science", 100)
Studentt.display_marks()

avg_score = Studentt.average()
print(f"Average score: {avg_score}")