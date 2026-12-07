class Dog:
    name = None 
    age = None
    isHappy = None
    def set_data(self, dog_name, age, isHappy):
        self.name = dog_name
        self.age = age
        self.isHappy = isHappy
    def get_data(self):
        print('Name:', self.name, 'Age: ', self.age, self.isHappy)

dog = Dog()
dog.name = 'Tuzik'
dog.age = 3
dog.isHappy = True

print(dog.name)
dog2 = Dog()
dog2.set_data('Jessy', 5, True)
dog2.get_data()