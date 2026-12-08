class Circle:
   ## area seems to be private variable which can be accessed only in the Circle
    def calculateArea(self):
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
    c = Circle();
    
    c.radius = -10;
    print(c.calculateArea());
  
    c.radius = 10;
    print(c.calculateArea());

    print(c.calculateArea());
    c.area = 40;
    
    c = Circle();
    print(c.calculateArea());

      
