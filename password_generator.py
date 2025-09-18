import random
import string
from datetime import datetime
import os

class PasswordGenerator:
    def __init__(self):
        # Character sets for password generation
        self.lowercase = string.ascii_lowercase  # a-z
        self.uppercase = string.ascii_uppercase  # A-Z
        self.numbers = string.digits             # 0-9
        self.symbols = "!@#$%^&*()_+-=[]{}|;:,.<>?"
        
    def get_user_preferences(self):
        """Get user preferences for password generation"""
        print("\n=== Password Generator Settings ===")
        
        # Get password length
        while True:
            try:
                length = int(input("Enter password length (minimum 4): "))
                if length < 4:
                    print("Password must be at least 4 characters long!")
                    continue
                break
            except ValueError:
                print("Please enter a valid number!")
        
        # Get character type preferences
        print("\nChoose character types to include:")
        include_uppercase = input("Include uppercase letters (A-Z)? (y/n): ").lower() == 'y'
        include_numbers = input("Include numbers (0-9)? (y/n): ").lower() == 'y'
        include_symbols = input("Include symbols (!@#$...)? (y/n): ").lower() == 'y'
        
        # Always include lowercase (minimum requirement)
        include_lowercase = True
        
        return {
            'length': length,
            'lowercase': include_lowercase,
            'uppercase': include_uppercase,
            'numbers': include_numbers,
            'symbols': include_symbols
        }
    
    def build_character_set(self, preferences):
        """Build the character set based on user preferences"""
        characters = ""
        
        if preferences['lowercase']:
            characters += self.lowercase
        if preferences['uppercase']:
            characters += self.uppercase
        if preferences['numbers']:
            characters += self.numbers
        if preferences['symbols']:
            characters += self.symbols
            
        return characters
    
    def generate_single_password(self, preferences):
        """Generate a single password based on preferences"""
        characters = self.build_character_set(preferences)
        
        if not characters:
            return "Error: No character types selected!"
        
        # Generate random password
        password = ""
        for _ in range(preferences['length']):
            password += random.choice(characters)
        
        return password
    
    def generate_multiple_passwords(self, preferences, count):
        """Generate multiple passwords"""
        passwords = []
        
        for i in range(count):
            password = self.generate_single_password(preferences)
            passwords.append(f"Password {i+1}: {password}")
        
        return passwords
    
    def save_passwords_to_file(self, passwords, preferences):
        """Save generated passwords to a file"""
        # Create filename with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"passwords_{timestamp}.txt"
        
        try:
            with open(filename, 'w') as file:
                file.write("=== Generated Passwords ===\n")
                file.write(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                file.write(f"Length: {preferences['length']} characters\n")
                file.write(f"Settings: ")
                
                # Write settings info
                settings = []
                if preferences['lowercase']:
                    settings.append("lowercase")
                if preferences['uppercase']:
                    settings.append("uppercase")
                if preferences['numbers']:
                    settings.append("numbers")
                if preferences['symbols']:
                    settings.append("symbols")
                
                file.write(", ".join(settings) + "\n")
                file.write("-" * 40 + "\n\n")
                
                # Write passwords
                for password in passwords:
                    file.write(password + "\n")
                
                file.write("\n" + "=" * 40 + "\n")
                file.write("⚠️  SECURITY REMINDER:\n")
                file.write("- Store this file securely\n")
                file.write("- Don't share passwords via email\n")
                file.write("- Delete this file after using passwords\n")
            
            print(f"\n✅ Passwords saved to: {filename}")
            
        except Exception as e:
            print(f"\n❌ Error saving file: {e}")
    
    def display_password_strength(self, preferences):
        """Display information about password strength"""
        strength_score = 0
        feedback = []
        
        if preferences['length'] >= 8:
            strength_score += 2
        elif preferences['length'] >= 6:
            strength_score += 1
        else:
            feedback.append("Consider using at least 8 characters")
        
        if preferences['uppercase']:
            strength_score += 1
        else:
            feedback.append("Adding uppercase letters increases security")
            
        if preferences['numbers']:
            strength_score += 1
        else:
            feedback.append("Adding numbers increases security")
            
        if preferences['symbols']:
            strength_score += 2
        else:
            feedback.append("Adding symbols greatly increases security")
        
        # Determine strength level
        if strength_score >= 5:
            strength = "🔒 STRONG"
        elif strength_score >= 3:
            strength = "🔐 MEDIUM"
        else:
            strength = "🔓 WEAK"
        
        print(f"\n--- Password Strength: {strength} ---")
        if feedback:
            print("💡 Suggestions to improve:")
            for suggestion in feedback:
                print(f"   • {suggestion}")

def main():
    """Main function to run the password generator"""
    print("🔐 Welcome to Simple Password Generator!")
    print("This tool helps you create secure passwords.")
    
    # Create password generator object
    generator = PasswordGenerator()
    
    while True:
        print("\n" + "="*50)
        print("MAIN MENU")
        print("="*50)
        print("1. Generate single password")
        print("2. Generate multiple passwords")
        print("3. View password tips")
        print("4. Exit")
        
        choice = input("\nChoose an option (1-4): ")
        
        if choice == '1':
            # Generate single password
            preferences = generator.get_user_preferences()
            generator.display_password_strength(preferences)
            
            password = generator.generate_single_password(preferences)
            print(f"\n🎯 Your generated password: {password}")
            
            # Ask if user wants to save
            save = input("\nSave to file? (y/n): ").lower() == 'y'
            if save:
                generator.save_passwords_to_file([f"Generated Password: {password}"], preferences)
        
        elif choice == '2':
            # Generate multiple passwords
            preferences = generator.get_user_preferences()
            
            while True:
                try:
                    count = int(input("\nHow many passwords to generate? (1-20): "))
                    if 1 <= count <= 20:
                        break
                    else:
                        print("Please enter a number between 1 and 20!")
                except ValueError:
                    print("Please enter a valid number!")
            
            generator.display_password_strength(preferences)
            
            print(f"\n🎯 Generating {count} passwords...")
            passwords = generator.generate_multiple_passwords(preferences, count)
            
            print("\n--- Generated Passwords ---")
            for password in passwords:
                print(password)
            
            # Ask if user wants to save
            save = input(f"\nSave all {count} passwords to file? (y/n): ").lower() == 'y'
            if save:
                generator.save_passwords_to_file(passwords, preferences)
        
        elif choice == '3':
            # Show password tips
            print("\n🛡️  PASSWORD SECURITY TIPS:")
            print("=" * 40)
            print("✅ Use at least 8 characters")
            print("✅ Mix uppercase and lowercase letters")
            print("✅ Include numbers and symbols")
            print("✅ Avoid personal information (names, dates)")
            print("✅ Use different passwords for different accounts")
            print("✅ Don't share passwords via email or text")
            print("✅ Consider using a password manager")
            print("✅ Change passwords regularly")
        
        elif choice == '4':
            print("\n👋 Thank you for using Password Generator!")
            print("Stay secure online! 🔐")
            break
        
        else:
            print("\n❌ Invalid option! Please choose 1-4.")
        
        # Wait for user to press Enter before continuing
        input("\nPress Enter to continue...")

# Run the program
if __name__ == "__main__":
    main()