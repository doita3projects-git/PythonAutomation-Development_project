import random
def check_email_format(email):
    if email.count("@") != 1:
        return False

    username, domain = email.split("@")

    if len(username) == 0 or len(domain) < 3:
        return False

    if "." not in domain:
        return False

    if domain.startswith(".") or domain.endswith("."):
        return False

    return True

def create_password(size):
    letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
    digits = "0123456789"

    result = ""

    for i in range(size):
        if random.choice([True, False]):
            result += random.choice(letters)
        else:
            result += random.choice(digits)

    return result

def text_summary(text):
    characters = 0
    words = 1 if text else 0

    for ch in text:
        characters += 1
        if ch == " ":
            words += 1

    return characters, words

def build_fibonacci(n):
    first = 0
    second = 1
    result = []

    count = 0
    while count < n:
        result.append(first)
        temp = first + second
        first = second
        second = temp
        count += 1

    return result

print("===== Level 2: Core Python Programs (Original) =====")

email_input = input("\nEnter your email: ")
if check_email_format(email_input):
    print("Email format is correct")
else:
    print("Email format is incorrect")

# Password Generation
length = int(input("\nEnter desired password length: "))
print("Generated Password:", create_password(length))

text_input = input("\nEnter any sentence: ")
char_count, word_count = text_summary(text_input)
print("Character Count:", char_count)
print("Word Count:", word_count)

terms = int(input("\nEnter number of terms for Fibonacci: "))
print("Fibonacci Series:", build_fibonacci(terms))

print("\nProgram Finished Successfully!")