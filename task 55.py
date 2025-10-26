import hashlib

users = {
    "admin": {
        "password": hashlib.md5("admin123".encode()).hexdigest(),
        "full_name": "Іваненко Іван Іванович"
    },
    "user1": {
        "password": hashlib.md5("mypassword".encode()).hexdigest(),
        "full_name": "Петренко Петро Петрович"
    },
    "user2": {
        "password": hashlib.md5("python123".encode()).hexdigest(),
        "full_name": "Сидоренко Ольга Олександрівна"
    }
}

def authenticate(login, password):
    if login not in users:
        print("❌ Користувача не знайдено.")
        return False

    hashed_input = hashlib.md5(password.encode()).hexdigest()
    stored_hash = users[login]["password"]

    if hashed_input == stored_hash:
        print(f"✅ Вітаємо, {users[login]['full_name']}! Успішний вхід.")
        return True
    else:
        print("❌ Невірний пароль.")
        return False


login_input = input("Введіть логін: ")
password_input = input("Введіть пароль: ")

authenticate(login_input, password_input)