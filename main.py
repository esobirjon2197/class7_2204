

# 12-m
class GameCharacter:
    def __init__(self, name, health):
        self.name = name
        self.health = health

    def attack(self, damage):
        self.health -= damage
        print(f"{self.name} zarar oldi: {self.health} HP qoldi")

    def heal(self, amount):
        self.health += amount
        print(f"Tiklandi: {self.health} HP")


g = GameCharacter("Ali", 100)
g.attack(30)
g.heal(20)


# 13-m
class Course:
    def __init__(self, title, students_count, capacity):
        self.title = title
        self.students_count = students_count
        self.capacity = capacity

    def enroll(self):
        if self.students_count < self.capacity:
            self.students_count += 1
            print("Ro‘yxatdan o‘tdi")
        else:
            print("Joy yo‘q")


c = Course("Python", 2, 3)
c.enroll()
c.enroll()

