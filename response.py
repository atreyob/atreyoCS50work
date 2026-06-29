from validator_collection import validators, checkers, errors
user_input = input("Whats your email address: ")
# The value of email_address will now be "test@domain.dev"

try:
    email_address = validators.email(user_input)
    print("Valid")
except errors.EmptyValueError:
    print("Invalid")
except errors.InvalidEmailError:
    print("Invalid")
