from time import sleep

def contador(n):
    for i in range(n):
        print("before")
        sleep(1)
        yield i 
        print("After")

g = contador(5)

for value in contador(5):
    print(value)
