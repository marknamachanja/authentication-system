import hashlib
import getpass  # Used to hide password input in terminal 

# --- Component 1: Security Utilities ---
class SecurityUtils:
    """
    Handles cryptographic operations and validation logic.
    """
    
    @staticmethod
    def hash_password(password):
        """
        Hashes a password using SHA-256(Secure Hash Algorithm-256).
        Security Concept: One-way encryption. We cannot reverse this to get the password back.
        """
        # Encode string to bytes, then hash
        return hashlib.sha256(password.encode('utf-8')).hexdigest()

    @staticmethod
    def validate_strength(password):
        """
        Checks if the password meets complexity requirements.
        """
        if len(password) < 8:
            return False, "Error: Password must be at least 8 characters long."
        if not any(char.isupper() for char in password):
            return False, "Error: Password must contain at least one uppercase letter."
        if not any(char.islower() for char in password):
            return False, "Error: Password must contain at least one lowercase letter."
        if not any(char.isdigit() for char in password):
            return False, "Error: Password must contain at least one number."
        
        return True, "Password strength is acceptable."

# --- Component 2: User Model ---
class User:
    """
    Represents a user in the system.
    Security Concept: Secure Storage. We only store the hash, never the plain text.
    """
    def __init__(self, username, password_hash):
        self.username = username
        self.password_hash = password_hash

    def __str__(self):
        return f"User: {self.username} (Hash: {self.password_hash[:10]}...)"

# --- Component 3: Authentication System ---
class AuthSystem:
    """
    Manages user registration and login processes.
    """
    def __init__(self):
        # Simulating a database with a dictionary
        self.users_db = {} 

    def register(self):
        print("\n--- REGISTRATION ---")
        
        username = input("Enter a username: ").strip()

        if username in self.users_db:
            print("Error: Username already exists.")
            return

        # Using getpass to hide input
        try:
            password = getpass.getpass("Enter password: ")
        except:
            password = input("Enter password: ")
            print("Password must be at least 8 characters long, contain uppercase, lowercase, and a number.")

        # 1. Validate Input
        is_valid, message = SecurityUtils.validate_strength(password)
        if not is_valid:
            print(message)
            return

        # 2. Hash Password for even more secure storage
        hashed_pw = SecurityUtils.hash_password(password)

        # 3. Store User
        new_user = User(username, hashed_pw)
        self.users_db[username] = new_user
        print(f"Success: User '{username}' registered securely.")

    def login(self):
        print("\n--- LOGIN ---")
        username = input("Enter username: ").strip()
        
        try:
            password = getpass.getpass("Enter password: ")
        except:
            password = input("Enter password: ")

        # Access Control Logic
        if username not in self.users_db:
            print("Login Failed: Invalid username or password.") 
            return

        stored_user = self.users_db[username]
        
        # 4. Authenticate (Compare Hashes)
        input_hash = SecurityUtils.hash_password(password)
        
        if input_hash == stored_user.password_hash:
            print(f"ACCESS GRANTED. Welcome back, {username}!")
        else:
            print("Login Failed: Invalid username or password.")

# --- Main Execution Block ---
if __name__ == "__main__":
    system = AuthSystem()
    
    while True:
        print("\n1. Register\n2. Login\n3. Exit")
        choice = input("Select an option: ")
        
        if choice == '1':
            system.register()
        elif choice == '2':
            system.login()
        elif choice == '3':
            print("Exiting system.")
            break
        else:
            print("Invalid option.")