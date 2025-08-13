print("Welcome to \"Introduction to Python\"")
print('Welcome to\u2014Introduction to Python')
print("Welcome" + " \u8212Mary\0") #NULL character
print("Welcome", "John")
print('Welcome Susan\n\
How is the wether?\n\
Has it been shorn yet?')
print("hello")

number=1
while(True):
    number=1-number
    break

def fn(num):
    if num<0:
        return
    print(num)
    fn(num-1)
fn(8)