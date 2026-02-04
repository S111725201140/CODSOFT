import random
import string

def generate_password(length):
    """Generates a random password of a specified length."""
    # Define the possible characters for the password
    characters = string.ascii_letters + string.digits + string.punctuation
    
    # Ensure the length is a positive integer
    if length <= 0:
        return "Error: Password length must be a positive number."

    # Generate the password using random choices
    password = ''.join(random.choice(characters) for i in range(length))
    return password

def main():
    """Main function to handle user input and display the password."""
    print("Welcome to the Password Generator!")
    
    try:
        # Prompt user for input
        length = int(input("Enter the desired length of the password: "))
        
        # Generate and display the password
        password = generate_password(length)
        print(f"\nGenerated Password: {password}")

    except ValueError:
        # Handle non-integer input
        print("Error: Invalid input. Please enter a numerical value for the length.")

if __name__ == "__main__":
    main()