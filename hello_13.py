#Ask user for their name

#Remove whitespace from left side of the str. Note: there are lstrip and rstrip meaning left and right strip
name = input("What is your name? ").strip().title()

# Say hello to user
print(f"hello, {name}")
     