import random
import string

try:
    import pyperclip
    HAS_CLIPBOARD = True
except ImportError:
    HAS_CLIPBOARD = False

def get_user_preferences():
    while True:
        try:
            length = int(input("Enter desired password length (minimum 4): "))
            if length < 4:
                print("⚠️ Password should be at least 4 characters long for strength.")
                continue
            break
        except ValueError:
            print("❌ Please enter a valid number.")
    
    print("\nInclude the following in your password:")
    include_lowercase = input("✅ Lowercase letters? (y/n): ").strip().lower() == 'y'
    include_uppercase = input("✅ Uppercase letters? (y/n): ").strip().lower() == 'y'
    include_numbers   = input("✅ Numbers? (y/n): ").strip().lower() == 'y'
    include_symbols   = input("✅ Special characters? (y/n): ").strip().lower() == 'y'

    if not any([include_lowercase, include_uppercase, include_numbers, include_symbols]):
        print("❌ You must select at least one character type.")
        return get_user_preferences()
    
    return length, include_lowercase, include_uppercase, include_numbers, include_symbols

def generate_password(length, use_lower, use_upper, use_digits, use_special):
    character_pools = []
    password = []

    if use_lower:
        character_pools.append(string.ascii_lowercase)
        password.append(random.choice(string.ascii_lowercase))

    if use_upper:
        character_pools.append(string.ascii_uppercase)
        password.append(random.choice(string.ascii_uppercase))

    if use_digits:
        character_pools.append(string.digits)
        password.append(random.choice(string.digits))

    if use_special:
        special_chars = "!@#$%^&*()-_=+[]{}|;:,.<>?/"
        character_pools.append(special_chars)
        password.append(random.choice(special_chars))

    all_chars = ''.join(character_pools)

    # Fill the rest of the password length
    remaining_length = length - len(password)
    password += random.choices(all_chars, k=remaining_length)

    # Shuffle the final password to mix guaranteed chars
    random.shuffle(password)

    return ''.join(password)

def main():
    print("🔐 Welcome to the Python Password Generator 🔐\n")
    
    length, use_lower, use_upper, use_digits, use_special = get_user_preferences()
    password = generate_password(length, use_lower, use_upper, use_digits, use_special)
    
    print("\n✅ Generated Password:")
    print(password)

    if HAS_CLIPBOARD:
        pyperclip.copy(password)
        print("📋 Password copied to clipboard!")
    else:
        print("📋 (Install 'pyperclip' to enable clipboard copying)")

if __name__ == "__main__":
    main()
