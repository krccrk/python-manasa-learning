string = "Hello, World!"
print(string)  # Output: Hello, World!
print(id(string))  # Output: 14071234567890

string = "Hello, Python!"
print(string)  # Output: Hello, Python! 
print(id(string))  # Output: 14071234567890 (different from the previous id, as a new string object is created)

# It Creates new memory location for the new string, demonstrating that strings are immutable in Python.

#In python even int, float, and other primitive data types are immutable. When you perform operations that modify these types, a new object is created in memory rather than modifying the existing object. This behavior is consistent across all immutable types in Python.

num = 10
print(num)  # Output: 10
print(id(num))  # Output: 14071234567890

num += 5
print(num)  # Output: 15        
print(id(num))  # Output: 14071234567890 (different from the previous id, as a new int object is created)