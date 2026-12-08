class Employee:
    # Shared across all instances (like a C# static field)
    company_name = "TechCorp"

    def __init__(self, name):
        # Unique to each instance
        self.name = name

print(Employee.company_name)  # "TechCorp"
c = Employee("Alice")
print( c.__dict__)  # "TechCorp" {'name': 'Alice'}