# Online Python compiler (interpreter) to run Python online.
# Write Python 3 code in this online editor and run it.
item = "Bananana"
Item = "Apple"
item_one = "Mango"
print(item,Item)
print("Hello " + item_one)

integer_no = 123
word = "text"
word_no = "12"
isHappy = True
fruit_list = ["apple", "mango", "Banana"]
print(integer_no)
print(word)
print(isHappy)
print(fruit_list)

print("Hello " + str(integer_no))
# print(integer_no + int(word))
print(integer_no + int(word_no))


age = 18
if age > 18:
    print("Legal Age")
elif age == 18:
    print("Congrats! you just turned 18")
else:
    print("Minor")

for i in range(3):
    print("Hello", i+1)
print(range(3))

for fruit_name in fruit_list:
    print(fruit_name)
    
i = 0
while i<5:
    i = i+1
    print(i)
    
#infinte loop
while True:
    user_input = input("Enter Something >> ")
    if user_input == "0":
        print("We are done here!")
        break

def say_hello(name):
    print("Helllo ",name)
    
say_hello("Mario")
say_hello("James")

def funct_one():
    pass
def funct_two():
    pass

funct_one()

number = input("Please enter a number >> ")
try:
    print(10 + int(number))
except:
    print("That is not a valid number!")