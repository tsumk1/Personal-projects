#Спадкування, Поліморфізм 
class Build: 
    year = None
    city = None

    def __init__(self, year, city):
        self.year  = year
        self.city = city 

        self.get_info()
        

    def get_info(self):
        
        print("Year: ", self.year, " City: ", self.city, sep = "")

class School(Build):
    pupils = None
    
print("---School---")
school = School(1991, "Kyiv")
school.pupils = 666
print("Pupils: ", school.pupils)
print("---Building---")
house = Build(1894, "London")

