# Ask user for their name

# Remove whitespace from the left side of the str. Note: there are lstrip and rstrip meaning left and right strip
name = input("What is your name? ").strip().title()

# Split user's name into first name and last name
first, last = name.split(" ")

# Say hello to user
print(f'hello, {first}')