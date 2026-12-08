class Student:

    def __init__(self, name:str, age:int):
        self.name =name;
        self._age = age;
        self.__id = name+str(age);
    
    def setId(self,id:str):
        self.__id =id;

class Alumni(Student):
    def __init__(self,name:str, age:int, companyName:str):
        super().__init__(name,age);
        self.companyName =companyName;
        self.name = "Alumni Buddy";
        self._age = 50;
        self.__id ="Al"+name+str(id);



##Its KInd of test block to validate the methods
print('Name###',__name__);
if __name__ == "__main__":
    s =  Student('manasa',18);
    s.name ="manasa rajesh kumar";
    s._age=19;
    s.setId("55");
    #rint(s._Student__id,s._age, s.name,s.__dict__);

    a = Alumni("alumini name", 35,"Microsoft")
    a.__id = "A45"
    print(a.__dict__);

    