import storage
from auth import register_account, login, delete_account, change_password, logout
from book import (ask_int, add_book, delete_book, update_book, read_book,
                  borrow_book, return_book, check_book, show_borrow_records)

storage.try_load()


def user_menu(name):
    while True:
        print(f"\n欢迎读者 {name} 使用图书管理系统")
        print("1 借书  2 还书  3 查看图书  4 检索图书  5 修改密码  6 退出登录")
        act_num = ask_int("请按你操作的按键：")
        if act_num == 1:
            borrow_book(name)
        elif act_num == 2:
            return_book(name)
        elif act_num == 3:
            read_book()
        elif act_num == 4:
            check_book()
        elif act_num == 5:
            change_password()
        elif act_num == 6:
            logout()
            print("已退出登录")
            return
        else:
            print("请输入 1-6 之间的数字")


def admin_menu(name):
    while True:
        print(f"\n欢迎管理者 {name} 使用图书管理系统")
        print("1 加书  2 删书  3 更新书籍信息  4 查看图书  5 查看借阅记录  6 退出登录")
        act_num = ask_int("请按你操作的按键：")
        if act_num == 1:
            add_book()
        elif act_num == 2:
            delete_book()
        elif act_num == 3:
            update_book()
        elif act_num == 4:
            read_book()
        elif act_num == 5:
            show_borrow_records()
        elif act_num == 6:
            logout()
            print("已退出登录")
            return
        else:
            print("请输入 1-6 之间的数字")


def main():
    while True:
        print("\n=== 图书管理系统 ===")
        print("1 注册用户  2 注销用户  3 登录  4 退出系统")
        num = ask_int("请输入你要操作的按键：")

        if num == 1:
            register_account()
        elif num == 2:
            delete_account()
        elif num == 3:
            flag = login()
            if not flag:
                continue
            role, name = flag
            if role == "user":
                user_menu(name)
            elif role == "admin":
                admin_menu(name)
            else:
                print("未知的用户身份，请联系管理员")
        elif num == 4:
            print("感谢使用，再见！")
            break
        else:
            print("请输入 1-4 之间的数字")


if __name__ == "__main__":
    main()
