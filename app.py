from users import add_user, login, is_admin

def main():
    add_user("alice", "1234")
    add_user("bob", "pass", role="admin")

    print("login alice wrong pass:", login("alice", "nope"))
    print("is_admin bob:", is_admin("bob"))
    print("is_admin charlie:", is_admin("charlie"))

if __name__ == "__main__":
    main()
