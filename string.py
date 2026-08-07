#string
name = input("Enter your first name: ")
print("Length of name:", len(name))

text = input("Enter a string: ")
count = text.count("q")
print("'q' occurs", count, "times")

pwd = input("Enter password: ")
print("Weak" if len(pwd) < 8 else "Strong")

comment = input("Enter your comment: ")
print("Characters remaining:", 120 - len(comment))

sentence = input("Enter a sentence: ")
print("'m' appears", sentence.lower().count("m"), "times")

email = input("Enter email text: ")
c = email.lower().count("free")
print("Spam" if c > 3 else "Not spam")