s = "Mancala"
lst = ["M", "a", "n", "c", "a", "l", "a"]

# 1. Empty versions
empty_str = ""
empty_list = []

##
##Character	        m	a	n	c	a	l	a
##Positive Index	0	1	2	3	4	5	6
####Negative Index	-7	-6	-5	-4	-3	-2	-1


# 2. Indexing & Negative Indexing
print(s[0], lst[0])       # M M
print(s[-1], lst[-1])     # a a
print(s[-2], lst[-2])     #l l
    #l l
#Mancala
# 3. Slicing (returns the same type: str -> str, list -> list)
print(s[0:3])             # "Man"
print(s[2:6])             # "ncala"
print(s[2:])              # "ncala"
print('last',s[-2:], lst[-2:]) 
print("s[-4:-1]",s[-4:-1])   # "cal" (s[-4] is 'c' and s[-1] is 'a', so the slice is 'cal')
print("s[-4:2]",s[-4:2])   #WRONG OUTPUT: "nc" (s[-4] is 'c' and s[2] is 'n', so the slice is empty)
print(lst[0:3])           # ['M', 'a', 'n']
print(s[1:5:2])           # "aca" (s[1] is 'a', s[5] is 'l', and the step is 2, so it takes every second character)

##Steps\
print("s[::-1]",s[::-1])             # "alacnaM"
print("lst[::-1]",lst[::-1])           # ['a', 'l', 'a', 'c', 'n', 'a', 'M']
print(lst[::2])          # ['M', 'n', 'a']


# 4. Length & Membership
print(len(s), len(lst))   # 7 7
print("c" in s, "c" in lst) # True True

# 5. Concatenation (+) and Repetition (*)
print(s + "!")            # "Mancala!"
print(lst + ["!"])        # ['M', 'a', 'n', 'c', 'a', 'l', 'a', '!']
print("Go" * 2)           # "GoGo"
print(["Go"] * 2)         # ['Go', 'Go']
