import pymysql as connector


con = connector.connect(
            host="localhost",
            port=3306,
            user="root",
            password="Patelmd@42400",
            database="voting_system",
            cursorclass=connector.cursors.DictCursor
        )
query= """
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(50) UNIQUE,
            password INT,
            age INT,
            nationality VARCHAR(50)
        )
        """
cur =con.cursor()
cur.execute(query)
# print("table created")

def register():
    username = input("Enter new username: ")
    password = input("Enter new password: ")
    age = int(input("Enter age: "))
    nationality = input("Enter nationality: ")

    cur.execute("SELECT * FROM users WHERE username=%s", (username,))
    if cur.fetchone():
        print("User already exists! Try login.")
        return

    cur.execute(
        "INSERT INTO users(username, password, age, nationality) VALUES (%s, %s, %s, %s)",
        (username, password, age, nationality)
    )
    con.commit()
    print("✅ Registration successful! Please login now.")

def login(func):
    def check(credential):
        username = credential.get('username')
        password = credential.get('password')

        cur.execute("SELECT * FROM users WHERE username=%s AND password=%s", (username, password))
        user = cur.fetchone()

        if user:
            print("Login successful!")
            return func(credential)
        else:
            print("Login failed! Wrong username or password.")
    return check

def age(func):
    def check(credential):
        username = credential.get("username")
        cur.execute("SELECT age, nationality FROM users WHERE username=%s", (username,))
        user = cur.fetchone()

        if not user:
            print("User not found in database!")
            return

        if user['age'] > 18 and user['nationality'].lower() == 'india':
            print("You are eligible for voting")
            return func(credential)
        else:
            print("Not eligible for voting")
    return check

# Voting function
@login
@age
def vote(credential):
    print("\n-----------------------------------------")
    print("🎉 Welcome to the voting system! Please select a vehicle:")
    print("1: 🚗 Car")
    print("2: 🏍️ Bike")
    print("3: 🚕 Taxi")
    print("4: 🚖 Auto Rickshaw")
    print("5: 🚲 Cycle")

    try:
        opt = int(input("Enter a number (1-5): "))
    except:
        print("Invalid input — please enter a number!")
        return

    match opt:
        case 1: print("You voted 🚗 Car")
        case 2: print("You voted 🏍️ Bike")
        case 3: print("You voted 🚕 Taxi")
        case 4: print("You voted 🚖 Auto Rickshaw")
        case 5: print("You voted 🚲 Cycle")
        case _: print("⚠ Vote only for the given vehicle")

# Main 
while True:
    print("\n1. Register")
    print("2. Login & Vote")
    print("3. Exit")

    try:
        ch = int(input("Enter your choice: "))
    except:
        print("Enter a valid number!")
        continue

    if ch == 1:
        register()

    elif ch == 2:
        username = input("Enter username: ")
        password = input("Enter password: ")
        dict1 = {'username': username, 'password': password}
        vote(dict1)

    elif ch == 3:
        print("Thank you!")
        break

    else:
        print("Invalid choice! Try again.")