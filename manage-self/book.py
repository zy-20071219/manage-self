# ======管理图书======
#  CRUD-[create read update delete]
import storage

def ask_int(prompt):
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("请输入有效的数字")


def find_book(book_id, title):
    for book in storage.book_data_json:
        if book["id"] == book_id and book["title"] == title:
            return book
    return None


# 添加图书
def add_book():
    book_id = ask_int("请输入书本编号：")
    title = input("请输入书本名称：").strip()

    for book in storage.book_data_json:
        if book["id"] == book_id:
            print("该编号已被其他书籍占用，请重新操作")
            return
        if book["title"] == title:
            print("该书已存在")
            return

    author = input("请输入本书作者：").strip()
    storage.book_data_json.append({
        "id": book_id,
        "title": title,
        "author": author,
        "borrower": None,
        "borrowed": False
    })
    storage.data_book_save()
    print("添加成功")


# 删除图书
def delete_book():
    book_id = ask_int("请输入书本编号：")
    title = input("请输入书本名称：").strip()
    target = find_book(book_id, title)

    if target is None:
        print("该书不存在")
        return

    storage.book_data_json.remove(target)
    # 借阅记录里也把这本书去掉
    for ids in storage.person_data_json.values():
        if book_id in ids:
            ids.remove(book_id)
    storage.data_book_save()
    storage.data_person_save()
    print("删书成功")


# 查看图书
def read_book():
    if not storage.book_data_json:
        print("图书馆暂无图书")
        return
    for book in storage.book_data_json:
        status = f"已借出（借阅人：{book['borrower']}）" if book["borrowed"] else "可借"
        print(f"编号：{book['id']}  书名：{book['title']}  作者：{book['author']}  状态：{status}")


# 更新图书信息（id， author， title）
def update_book():
    while True:
        book_id = ask_int("请输入书本编号（输入0退出）：")
        if book_id == 0:
            return
        title = input("请输入书本名称：").strip()
        target = find_book(book_id, title)

        if target is None:
            print("信息核对错误，修改操作失败，请重新操作！")
            continue

        print("修改id:1, 修改author:2, 修改title:3, 退出:4")
        act_num = ask_int("请输入你要修改的操作按键：")

        if act_num == 1:
            new_id = ask_int("id改为：")
            if any(book["id"] == new_id for book in storage.book_data_json):
                print("该id已被占用，请重新选择")
                continue
            target["id"] = new_id
            for ids in storage.person_data_json.values():
                if book_id in ids:
                    ids[ids.index(book_id)] = new_id
            storage.data_book_save()
            storage.data_person_save()
            print("修改成功")

        elif act_num == 2:
            target["author"] = input("请输入修改后的作者名：").strip()
            storage.data_book_save()
            print("修改成功")

        elif act_num == 3:
            new_title = input("请输入修改后的书籍名称：").strip()
            if any(book is not target and book["title"] == new_title for book in storage.book_data_json):
                print("该书名已存在")
                continue
            target["title"] = new_title
            storage.data_book_save()
            print("修改成功")

        elif act_num == 4:
            return

        else:
            print("请输入 1-4 之间的数字")


# 借阅图书
def borrow_book(user_name):
    book_id = ask_int("请输入图书id:")
    title = input("请输入图书名字：").strip()
    target = find_book(book_id, title)

    if target is None:
        print("查无此书")
        return
    if target["borrower"] is not None:
        print(f"该书已被 {target['borrower']} 借走")
        return

    target["borrowed"] = True
    target["borrower"] = user_name

    records = storage.person_data_json.setdefault(user_name, [])
    if book_id not in records:
        records.append(book_id)

    storage.data_book_save()
    storage.data_person_save()
    print("借书成功")


# 归还图书
def return_book(user_name):
    book_id = ask_int("请输入图书id:")
    title = input("请输入图书名字：").strip()
    target = find_book(book_id, title)

    if target is None:
        print("查无此书")
        return
    if not target["borrowed"]:
        print("该书目前未被借出，无需归还")
        return
    if target["borrower"] != user_name:
        print(f"这本书是 {target['borrower']} 借的，不能由你归还")
        return

    target["borrowed"] = False
    target["borrower"] = None

    records = storage.person_data_json.get(user_name, [])
    if book_id in records:
        records.remove(book_id)

    storage.data_book_save()
    storage.data_person_save()
    print("还书成功")


# 检索书籍
def check_book():
    title = input("请输入图书名字：").strip()
    found = False
    for book in storage.book_data_json:
        if book["title"] == title:
            status = f"已借出（借阅人：{book['borrower']}）" if book["borrowed"] else "可借"
            print(f"编号：{book['id']}  书名：{book['title']}  作者：{book['author']}  状态：{status}")
            found = True
    if not found:
        print("图书馆中并无此书")


# 查看借阅记录（管理员）
def show_borrow_records():
    if not storage.person_data_json:
        print("暂无借阅记录")
        return
    id_map = {book["id"]: book["title"] for book in storage.book_data_json}
    for name, ids in storage.person_data_json.items():
        if not ids:
            print(f"{name}：暂无借阅")
        else:
            titles = [f"《{id_map.get(i, '已删除')}》(id={i})" for i in ids]
            print(f"{name}：{'、'.join(titles)}")
