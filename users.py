users = []

def add_user(username, password, role="user"):
    users.append({"username": username, "password": password, "role": role})
    return True

def remove_user(username):
    for u in users:
        if u["username"] == username:
            users.remove(u)
            return True
    return False

def login(username, password):
    for u in users:
        if u["username"] == username:
            return True
    return False

def get_user(username):
    for u in users:
        if u["username"] == username:
            return u
    return None

def is_admin(username):
    return get_user(username)["role"] == "admin"
