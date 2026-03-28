class Animal:
    def __init__(self, name, species, hunger_level=50):
        self.name = name
        self.species = species
        self.hunger_level = hunger_level

    def eat(self, food_amount):
        self.hunger_level = max(0, self.hunger_level - food_amount)
        return f"{self.name} поїв. Даний голод: {self.hunger_level}"

    def get_status(self):
        return f"{self.species} {self.name}: голод {self.hunger_level}%"


class Zoo:
    def __init__(self, zoo_name):
        self.zoo_name = zoo_name
        self.animals = []

    def add_animal(self, animal):
        self.animals.append(animal)
        print(f"До зоопарку '{self.zoo_name}' додано: {animal.name}")

    def feed_all_animals(self):
        print(f"\n--- Годування у зоопарку {self.zoo_name} ---")
        results = []
        for animal in self.animals:
            msg = animal.eat(30)
            results.append(msg)
            print(msg)
        return results

my_zoo = Zoo("Львівський Зоопарк")

lion = Animal("Сімба", "Лев", 80)
elephant = Animal("Джамбо", "Слон", 40)
penguin = Animal("Пінгві", "Пінгвін", 90)

my_zoo.add_animal(lion)
my_zoo.add_animal(elephant)
my_zoo.add_animal(penguin)

my_zoo.feed_all_animals()
