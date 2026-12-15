def check_password(pw):
    print(pw)
    return len(pw) >= 10 and " " not in pw
