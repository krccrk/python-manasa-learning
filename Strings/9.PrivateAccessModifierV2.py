from dataclasses import dataclass

@dataclass(frozen=True)
class Uniform:
    color:str
    sports_dress : str

class Student:
    __slots__ = ("__uniform")

    def __init__(self, name:str, gender:str):
        self.name = name;
        self.gender = gender;
        if self.gender == 'M':
            self._uniform = Uniform(color ='white', sports_dress ='grey');
            
        else:
            self._uniform = Uniform(color="dark blue", sports_dress ="black");
        self.uni = self.__uniform = self._uniform;
        

    # @property
    # def uniform(self):
    #     if self.gender == 'M':
    #         return Uniform(color ='white', sports_dress ='grey');
    #     else:
    #         return Uniform(color="dark blue", sports_dress ="black");

    @property
    def uniform(self):
        return self.__uniform;
        



student = Student("Manasa", 18);
print(student.uniform.color);
#student.uniform = Uniform(color ='white1', sports_dress ='grey1');
#student._uniform = Uniform(color ='white1', sports_dress ='grey1');
student.__uniform = Uniform(color ='white1', sports_dress ='grey1');
student.uni = Uniform(color ='uni_white', sports_dress ='uni_grey');
student.uniform.color="red";
print(student.uniform.color);
student.uni.color ="color";
print(student.uni.color);