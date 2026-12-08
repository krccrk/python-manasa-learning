class Circle:
    def __init__(self,radius: int):
        self.radius = radius;
        
    ## area seems to be private variable which can be accessed only in the Circle
    @property 
    def area(self):
        return 3.14 * self.radius * self.radius;

    @property
    def radius(self):
        return self._radius

    @radius.setter
    def radius(self, value: int):
        if value <= 0:
            raise ValueError("Radius must be greater than zero!")
        self._radius = value

if __name__ == "__main__":
    c = Circle(2);
    

    c.radius = 10;
    print(c.area);

    c.radius = -10;
    print(c.area);

    print(c.area);
    c.area = 40;
    
    c = Circle(-5);
    print(c.area);

      
