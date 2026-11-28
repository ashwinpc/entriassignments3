import re
def greet(func):
    def wrapper():
        print("Hello")
        func()
    return wrapper
@greet
def name():
    print("My name is Alice")
name()
print("--------------------")
text = "Email me at hello@example.com or admin@test.com. Call me at (123) 456-7890 or 987-654-3210. I love Python programming."
emails = re.findall(r'[\w.-]+@[\w.-]+\.\w+', text)
print("Emails:", emails)

# Find phone numbers
phones = re.findall(r'\(?\d{3}\)?[- ]?\d{3}[- ]?\d{4}', text)
print("Phone numbers:", phones)

# Replace Python with Java
new_text = text.replace("Python", "Java")
print("Updated text:", new_text)