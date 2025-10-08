class Samy :
    def __init__(self, name, nationality, age):
        self.name = name
        self.nationality = nationality
        self.age = age

    def introduce(self):
        print(f"Hi, I'm {self.name}, a {self.age} years old {self.nationality}.")

    def talk(self, topic):
        print(f"{self.name} is talking about {topic}")

    def eat(self, food):
        print(f"{self.name} is eating {food}")

    def sleep(self):
        print(f"{self.name} is sleeping")

Samy = Samy("Samy", "Indonesian", 18)
Samy.introduce()
Samy.talk("you")
Samy.eat("steak")
Samy.sleep()