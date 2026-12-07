#All caharactes as an Unicode value associated with it.
#Unicode table we can find here: https://unicode-table.com/en/
print(ord('A')) #65
print(ord('a')) #97
print(ord('0')) #48 
programming_language = "Python"
print(ord(programming_language[0])) #80

#interger to character
print(chr(65)) #A
print(chr(97)) #a
print(chr(48)) #0

#String comparison in Python is done using relational operators like ==, !=, <, >, <=, >=. 
# These operators compare the Unicode code points of the characters in the strings.