# Поліморфізм - один метод який по різному реагує на різні обʼєкти . І кіт і собака speak, 
# Але один буде мявкати, а інший гавкати (Ну дуже грубо)
class Dog:
    def speak(self):
        return "Гав!"

class Cat:
    def speak(self):
        return "Мяу!"

animals = [Dog(), Cat()]

for animal in animals:
    print(animal.speak())