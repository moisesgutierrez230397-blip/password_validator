class Password:

    def __init__(self, password):
        self.password = password

    def validate(self):
        is_valid = True
        message = ""

        # 1. Minimum length of 8 characters
        if len(self.password) < 8:
            is_valid = False
            message += "- Must be at least 8 characters long\n"

        # 2. At least one uppercase letter
        has_upper = False
        for c in self.password:
            if c.isupper():
                has_upper = True
        if not has_upper:
            is_valid = False
            message += "- Must contain at least one uppercase letter\n"

        # 3. At least one lowercase letter
        has_lower = False
        for c in self.password:
            if c.islower():
                has_lower = True
        if not has_lower:
            is_valid = False
            message += "- Must contain at least one lowercase letter\n"

        # 4. At least one number
        has_number = False
        for c in self.password:
            if c.isdigit():
                has_number = True
        if not has_number:
            is_valid = False
            message += "- Must contain at least one number\n"

        # 5. No number sequences (123, 456...)
        numbers = "0123456789"
        for i in range(len(numbers) - 2):
            sequence = numbers[i] + numbers[i+1] + numbers[i+2]
            if sequence in self.password:
                is_valid = False
                message += "- Cannot contain number sequences like 123, 456...\n"
                break

        # 6. No letter sequences (abc, def...)
        letters = "abcdefghijklmnopqrstuvwxyz"
        lower_pass = self.password.lower()
        for i in range(len(letters) - 2):
            sequence = letters[i] + letters[i+1] + letters[i+2]
            if sequence in lower_pass:
                is_valid = False
                message += "- Cannot contain letter sequences like abc, def...\n"
                break

        if is_valid:
            return True, "✅ Password is VALID"
        else:
            return False, "❌ Password is INCORRECT:\n" + message


#  RUN PROGRAM 
print("=== PASSWORD VALIDATOR ===")
my_pass = input("Enter your password: ")
p = Password(my_pass)
valid, result_message = p.validate()
print("\n" + result_message)