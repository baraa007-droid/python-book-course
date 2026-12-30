# Chapter 8.2.9-8.2.13 - string methods
s = "welcome to python"
print(s.isalnum(), s.islower(), "Welcome".isalpha(), "2012".isdigit())
print(s.endswith("thon"), s.startswith("good"))
print(s.find("come"), s.find("become"), s.rfind("o"), s.count("o"))
print(s.capitalize(), s.title())
t = "New England"
print(t.lower(), t.upper(), t.swapcase(), t.replace("England", "Haven"), t)
u = "   Welcome to Python\t"
print(repr(u.lstrip()), repr(u.rstrip()), repr(u.strip()))
w = "Welcome"
print("[" + w.center(15) + "]")
print("[" + w.ljust(15) + "]")
print("[" + w.rjust(15) + "]")
print("{} scored {:.1f}".format("Sara", 92.456))
