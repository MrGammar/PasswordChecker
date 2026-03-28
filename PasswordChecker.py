# Minimum 8 letters
# At least one digit, capital letter and special char
# Password cannot contain first and last name
# Blacklist of common passwords

def check_password_strength(password, first_name, last_name):

    # Check against personal data
    if first_name.lower() in password.lower() or last_name.lower() in password.lower():
        return ('Password cannot contain your name or surname.')

    # Check against common passwords
    common_passwords = {'password', 'admin', 'qwerty', 'abcdefgh'}
    if password.lower() in common_passwords:
        return ('This password uses common words. Try again.')

    # Analyze chars
    has_upper = False
    has_digit = False
    has_special = False
    special_chars = '!@#$%^&*()+-_='

    # Check if password hasn't got 8 chars or more
    if len(password) < 8:
        return ('Password is too short! It should have at least 8 characters.')

    # Check each char
    for char in password:
        if char.isupper():
            has_upper = True
        elif char.isdigit():
            has_digit = True
        elif char in special_chars:
            has_special = True

    # Summary
    if has_upper and has_digit and has_special:
        return 'Password is strong.'

    # Building feedback for weak passwords
    feedback = []
    if not has_upper:
        feedback.append('You need capital letter in your password.')
    if not has_digit:
        feedback.append('You need a digit in your password.')
    if not has_special:
        feedback.append('You need special character in your password.')

    return f'Password is too weak. {' '.join(feedback)}'


def main():
    print('---Password checker---')
    first_name = input('Enter your first name: ')
    last_name = input('Enter your last name: ')
    user_password = input('Enter your password: ')

    result = check_password_strength(user_password, first_name, last_name)
    print(result)


if __name__ == "__main__":
    main()
