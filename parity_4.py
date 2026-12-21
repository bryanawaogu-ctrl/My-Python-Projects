def main():
    x = int(input("What's x? "))
    if is_odd(x):
        print("odd")
    else:
        print("Even")


def is_odd(n):
    return n % 2 == 1

 
main()