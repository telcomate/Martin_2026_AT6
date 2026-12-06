from user_input_validator import UserInputValidator

# Two separate validators, used in the demonstration.
first_validator = UserInputValidator()
second_validator = UserInputValidator()

first_inputs = ["12", "-5", "abc", "7", "0"]
second_inputs = ["3.5", "42", " 8 ", "", "one"]

first_result = first_validator.validate_positive_integers(first_inputs)
print("First validator:", first_result)

second_result = second_validator.validate_positive_integers(second_inputs)
print("Second validator:", second_result)
