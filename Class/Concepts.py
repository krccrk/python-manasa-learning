### CLASS ####
   ## FIELDS ####
   ## PROPERTIES ####
        ## GET / SET ####
        ## GET / Private SET ###
        ## FROZEN ####
    ## STTAIC TYPES ## / ## INTERNAL TYPES ##
    ## METHODS ##

##-----------FIELDS ###########

# Circle stores information about one circle.
# Its radius is given when it is created; other attributes can be changed later.
class Circle:
    # This annotation describes the type of color but does not give it a value.
    color: str | None;
    # A class attribute shared by circles unless an instance changes it.
    border_thickness : float = 0.0;

    # __init__ runs automatically when we create a Circle, for example Circle(10).
    def __init__(self, radius : int):
        # self.radius belongs to this particular Circle object.
        self.radius = radius;
        # The double underscore makes Python treat this as a name-private attribute.
        self.__description = "A circle has radius and diameter. The area will be calculated as 3.14 * r * r"


c = Circle(10);
print(c.radius)
c.color ="yello";
c.border_thickness = 20;

##__dict__ is Python's default flexible storage dictionary for every object
print(c.__dict__)


## ----------END Fields ##########

## Properties ########

##Properties are better than fields because they let you control, validate, and compute data behind the scenes 
##without breaking any outside code that uses your class


## When to use properties instead of fields ######
from datetime import date

# Student stores a student's name and date of birth.
# This version calculates age whenever it is requested instead of storing it.
class Student:
    # __init__ is the constructor; it saves the values given when creating a Student.
    def __init__(self, name: str, dob: date):
        # These instance attributes (fields) belong to this Student object.
        self.name = name
        self.dob = dob

    # @property lets us read student.age like an attribute while running this method.
    # There is no setter, so callers can read age but cannot assign student.age.
    @property
    def age(self) -> int:
        # date.today() gives today's date.
        today = date.today()
        # Check whether the birthday has happened yet this year.
        has_had_birthday = (today.month, today.day) >= (self.dob.month, self.dob.day)
        # Return the year difference, minus one if the birthday has not happened yet.
        return today.year - self.dob.year - (0 if has_had_birthday else 1)

# Example: create a Student by giving a name and a date of birth.
student = Student("Manasa", date(2005, 8, 15))
# Without __slots__, a new attribute like hobbies can be added to this object.
student.hobbies ="Games";
print("NOWWWWWWWWWWWWWWWWWWW")
print(student.age)  # The property calculates the current age when we read it.
print(student.__dict__)
#print(student.__slots__)

###################################################
#student.age =40
###################################################

## Properties  RESTRICT DYNAMIC ADDING ##########
  
from datetime import date


# This second Student example shows the same age property with __slots__.
# __slots__ limits which instance attributes can be stored.
class Student:

    # Only name and dob may be stored on each Student object in this example.
    # This means we cannot add student.hobbies later.
    __slots__ = ("name","dob")

    # Save the two allowed values on this Student object.
    def __init__(self, name: str, dob: date):
        self.name = name
        self.dob = dob

    # This read-only property calculates age in the same way as the first example.
    @property
    def age(self) -> int:
        today = date.today()
        has_had_birthday = (today.month, today.day) >= (self.dob.month, self.dob.day)
        return today.year - self.dob.year - (0 if has_had_birthday else 1)

# Example: the slots version accepts the same constructor values.
student = Student("Manasa", date(2005, 8, 15))
########################################################

#
# This would raise AttributeError because "hobbies" is not listed in __slots__.
# student.hobbies ="Games";
#print(student.__dict__)
#############################################
# Print the allowed attribute names and the calculated age.
print(student.__slots__);
print(student.age)  # Automatically computes exact current age




from dataclasses import dataclass

##@dataclass(frozen=True)
@dataclass
class Uniform:
    color:str
    sports_dress : str

class Student:

    def __init__(self, name:str):
        self.name = name;

    @property
    def gender(self) -> str:
        return self._gender;

    @gender.setter
    def gender(self,gender:str):
        if gender == 'M':
            super().__setattr__("_gender", "Male") 
            self.uniform = Uniform(color ='white', sports_dress ='grey');
        else:
            super().__setattr__("_gender", "FeMale") 
            self.uniform = Uniform(color="dark blue", sports_dress ="black");

     # This bouncer intercepts EVERY assignment on 's'
     #  (including s._gender = "Test")
    def __setattr__(self, attr_name, value):
        if attr_name in ("_gender"):
            raise AttributeError(f"Cannot modify '{attr_name}' directly! Use 'student.gender' instead.")
        super().__setattr__(attr_name, value)

s = Student("manasa");

#s.gender ="F";
print(s.uniform, s.__dict__);
####################################
s._gender ="Test"
print(s.gender);

#####################


class Circle:
    # This annotation describes the type of color but does not give it a value.
    color: str | None;
    # A class attribute shared by circles unless an instance changes it.
    border_thickness : float = 0.0;

    # __init__ runs automatically when we create a Circle, for example Circle(10).
    def __init__(self, radius : int):
        # self.radius belongs to this particular Circle object.
        self.radius = radius;
        # The double underscore makes Python treat this as a name-private attribute.
        self.__description = "A circle has radius and diameter. The area will be calculated as 3.14 * r * r"
   ## @staticmethod

c =  Circle(10);
print(c.radius)
c.color ="yello";
c.border_thickness = 20;

##__dict__ is Python's default flexible storage dictionary for every object
print(c.__dict__)