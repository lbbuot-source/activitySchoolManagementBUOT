from abc import ABC, abstractmethod

# Exercise 1, 2 & 6: Abstract Base Class Person + Encapsulation + Abstraction
class Person(ABC):
    def __init__(self, name: str, age: int)
        self.name = name
        self._age = age  # Protected/encapsulated attribute (conventionally accessed via getter)

    def get_age(self) -> int:
        return self._age

    @abstractmethod
    def role(self) -> str:
        """Every subclass must define its own role() behavior."""
        pass

# Reflection (Exercise 2):
# Accessing _age through get_age() is better because it controls read access,
# hides internal representation, and lets you add validation or logging later
# without breaking external code.


# Exercise 3 & 5: Inheritance + Polymorphism (Student)
class Student(Person):
    def study(self) -> str:
        return f"{self.name} is studying"

    def role(self) -> str:
        return f"{self.name} is a student"


# Exercise 4 & 5: Inheritance + Polymorphism (Teacher)
class Teacher(Person):
    def teach(self) -> str:
        return f"{self.name} is teaching"

    def role(self) -> str:
        return f"{self.name} is a teacher"


# Exercise 7: Principal
class Principal(Person):
    def manage_school(self) -> str:
        return f"{self.name} is managing the school"

    def role(self) -> str:
        return f"{self.name} is the principal"


# Exercise 8: Guidance Counselor
class GuidanceCounselor(Person):
    def assist_students(self) -> str:
        return f"{self.name} is assisting students"

    def role(self) -> str:
        return f"{self.name} is a guidance counselor"


def main() -> None:
    # Exercise 6 check: Person cannot be instantiated directly
    # person1 = Person("Lina", 20)  # Raises TypeError

    # Exercise 3 & 5: Student
    lina = Student("Lina", 20)
    print(f"Name: {lina.name}")
    print(f"Age: {lina.get_age()} (note this age is privately accessed)")
    print(lina.study())
    print(lina.role())
    print()

    # Exercise 4 & 5: Teacher
    mona = Teacher("Mona", 30)
    print(f"Name: {mona.name}")
    print(f"Age: {mona.get_age()} (note this age is privately accessed)")
    print(mona.teach())
    print(mona.role())
    print()

    # Exercise 7: Principal
    mr_x = Principal("Mr. X", 55)
    print(f"Name: {mr_x.name}")
    print(f"Age: {mr_x.get_age()}")
    print(mr_x.manage_school())
    print(mr_x.role())
    print()

    # Exercise 8: Guidance Counselor
    counselor = GuidanceCounselor("Ms. Reyes", 38)
    print(f"Name: {counselor.name}")
    print(f"Age: {counselor.get_age()}")
    print(counselor.assist_students())
    print(counselor.role())
    print()

    # Exercise 9: Polymorphism across one collection (one interface, multiple behaviors)
    people = [lina, mona, mr_x]
    print("--- Exercise 9: Polymorphism Demo ---")
    for person in people:
        print(person.role())


if __name__ == "__main__":
    main()
Reflection Questions (Slide 16)How does encapsulation protect information in the Person class? It keeps age as _age instead of exposing direct casual writes, routing access through get_age() so you can guard or change how the data is read later.
How does Student inherit features from Person? By declaring class Student(Person):, it automatically receives __init__, self.name, _age, and get_age() without rewriting them.
Why can role() produce different results for different objects? Because each subclass overrides role() with its own implementation, so calling person.role() dispatches dynamically to that object's class (polymorphism).
Why is Person made an abstract class? To enforce a contract—any subclass must implement role(), and Person itself can't be instantiated as an incomplete generic record.
How do the four pillars work together in this program? Abstraction (Person(ABC)) defines the required role() interface, encapsulation (_age + get_age()) protects state, inheritance (Student, Teacher, Principal, GuidanceCounselor) reuses core attributes and methods, and polymorphism lets a single loop call role() across mixed objects cleanly.   
