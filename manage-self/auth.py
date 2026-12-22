import hashlib
import storage

# 对密码做 SHA-256 哈希
def hash_password(password):
    return hashlib.sha256(password.encode('utf-8')).hexdigest()


# 用户注册
def register_account():
    idcard = input("Please enter your card number: ").strip()
    for auth in storage.auth_data_json:
        if auth["idcard"] == idcard:
            print("该用户已存在")
            return

    name = input("Please enter your name: ").strip()
    password = hash_password(input("Please enter your password: ").strip())

    while True:
        role = input("Please enter your role (user/admin): ").strip()
        if role in ("user", "admin"):
            break
        print("身份只能是 user 或 admin，请重新输入")

    auth = {
        "name": name,
        "idcard": idcard,
        "password": password,
        "auth": role
    }
    storage.auth_data_json.append(auth)
    storage.auth_data_save()
    print("注册成功")


# 用户登录
def login():
    idcard = input("Please enter your card number: ").strip()
    password = hash_password(input("Please enter your password: ").strip())

    for auth in storage.auth_data_json:
        if auth["idcard"] == idcard and auth["password"] == password:
            print("登陆成功")
            return auth["auth"], auth["name"]

    print("输入信息错误或该用户不存在")
    return False


# 用户注销
def delete_account():
    idcard = input("Please enter your card number: ").strip()
    password = hash_password(input("Please enter your password: ").strip())

    target = None
    for auth in storage.auth_data_json:
        if auth["idcard"] == idcard and auth["password"] == password:
            target = auth
            break

    if target is None:
        print("输入信息错误或该用户不存在")
        return

    name = target["name"]
    storage.auth_data_json.remove(target)
    storage.auth_data_save()

    # 清掉该用户的借阅记录，并把他借的书恢复为可借状态
    storage.person_data_json.pop(name, None)
    storage.data_person_save()
    for book in storage.book_data_json:
        if book["borrower"] == name:
            book["borrower"] = None
            book["borrowed"] = False
    storage.data_book_save()

    print("注销成功")


# 用户退出
def logout():
    return False


# 修改密码
def change_password():
    idcard = input("Please enter your card number: ").strip()
    old_password = hash_password(input("Please enter your password: ").strip())

    target = None
    for auth in storage.auth_data_json:
        if auth["idcard"] == idcard and auth["password"] == old_password:
            target = auth
            break

    if target is None:
        print("输入信息错误或该用户不存在")
        return

    new_password = hash_password(input("Please enter your new password: ").strip())
    target["password"] = new_password
    storage.auth_data_save()
    print("密码修改成功")
