# ======数据存储======
import json
from json import JSONDecodeError
from pathlib import Path

path_file = Path(__file__).parent

book_storage_path = path_file / 'book.json'
person_storage_path = path_file / 'person.json'
path = path_file / "auth_data.json"

book_data_json = []
person_data_json = {}
auth_data_json = []


def try_load():
    global book_data_json
    global person_data_json
    global auth_data_json

    try:
        with open(book_storage_path, 'r', encoding='utf-8') as f:
            book_data_json = json.load(f)
    except FileNotFoundError:
        book_data_json = []
        print("图书数据文件不存在，使用空列表")
    except JSONDecodeError:
        book_data_json = []
        print("图书数据文件损坏，已重置为空列表")

    try:
        with open(person_storage_path, 'r', encoding='utf-8') as f:
            person_data_json = json.load(f)
    except FileNotFoundError:
        person_data_json = {}
        print("借阅数据文件不存在，使用空字典")
    except JSONDecodeError:
        person_data_json = {}
        print("借阅数据文件损坏，已重置为空字典")

    try:
        with open(path, 'r', encoding='utf-8') as f:
            auth_data_json = json.load(f)
    except FileNotFoundError:
        auth_data_json = []
        print("用户数据文件不存在，使用空列表")
    except JSONDecodeError:
        auth_data_json = []
        print("用户数据文件损坏，已重置为空列表")


def data_book_save():  # 图书信息
    with open(book_storage_path, 'w', encoding='utf-8') as f:
        json.dump(book_data_json, f, ensure_ascii=False, indent=4)


def data_person_save():  # 人物图书借阅信息
    with open(person_storage_path, 'w', encoding='utf-8') as f:
        json.dump(person_data_json, f, ensure_ascii=False, indent=4)


def auth_data_save():  # 用户信息
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(auth_data_json, f, ensure_ascii=False, indent=4)


if __name__ == "__main__":
    try_load()
