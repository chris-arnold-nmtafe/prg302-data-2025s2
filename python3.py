# print(2!=3)
# print(2<=3)
# print(3<=3)
# x = 5
# y = 10
# if (x == y):
#     print(x)
#     fruit=input("Type your fruit: ")
#     print("Sam has " + str(x) + " " + fruit + "s")
# elif x < y:
#     print("This is not a fruit.")
#     x = x * 2
# elif x > y:
#     fruit=input("Type your fruit: ")
#     print("Sam has waaay too many " + fruit + "s")
# else:
#     print("Sam has none of nothing :(")

#Ask the user about the weather
# hot = input("is it hot today? ")
# lecture = input("do you have a lecture today?")
# destination="nowhere"
# #Suggest something based on weather
# if lecture == "y":
#     print("no lecture")
#     destination="TAFE"
# else:
#     print("lecture")
#     if hot == "y":
#         destination="baech"
#     else:
#         destination="home"
# print("You're going to: " + destination)

people=["johnny",'jimmy','simon']
life_status=[True,False,True]
def send_letter_to_mum(name):
    print("dear mum, I'm sorry your son "\
           + name + " is dead.")
def buy_flowers():
    print("OK! got flowers")

for i in range(0,3):
    if not life_status[i]:
        buy_flowers()
    send_letter_to_mum(people[i])