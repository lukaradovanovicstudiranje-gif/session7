print(dir('x'))
print(help("x", capitalize))
c = "bob ATE piZZA"
print(s.capitalize())

print(s.count("A")) # 2 capital A in string
s = ("banana and another ana")
print(s.count("ana"))

# find finds the position of the first occurence
s = "banana"
print(s.find("ana")) # ana is found from position 1
print(s.find("ana", 2))

# replace, replace string inside string
print(s.replace("ana", "BOB"))
s = " I, like: to go out!"
print(s.split(""))

# remove punctuation from a sentence and extract words
punct = ",.!:"
for c in punct:
    s= s.replace(c, "")
print(s.split())
