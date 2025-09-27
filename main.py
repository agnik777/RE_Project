import re
from os.path import split
from pprint import pprint
import csv


def arrange_names(contacts_list):
    new_contacts_list = []
    for contact in contacts_list:
        contact_str = ' '.join(contact[:3])
        contact_name = contact_str.split()
        while len(contact_name) < 3:
            contact_name.append('')
        new_contact = contact_name + contact[3:]
        new_contacts_list.append(new_contact)
    return new_contacts_list

def group_contact(contacts_list):
    contact_len = len(contacts_list[0])
    contacts_lib = {}
    for contact in contacts_list:
        contact_key = (contact[0], contact[1])
        if contact_key not in contacts_lib:
            contacts_lib[contact_key] = contact[2:]
        else:
            for ind in range(contact_len - 2):
                if contacts_lib[contact_key][ind] != contact[ind + 2]:
                    contacts_lib[contact_key][ind] += contact[ind + 2]
    return [[key[0], key[1]] + val for key, val in contacts_lib.items()]

def arrange_phones(contacts_list):
    pattern = r"(\+7|8)\s?\(?(\d{3})\)?(-|\s)?(\d{3})-?(\d{2})-?(\d{2})((\s?)\(?(доб\.)?\s?(\d{4})\)?)?"
    repl = r"+7(\2)\4-\5-\6\8\9\10"
    patt = re.compile(pattern)
    for ind, contact in enumerate(contacts_list):
        contacts_list[ind][5] = patt.sub(repl, contact[5])
    return contacts_list

# читаем адресную книгу в формате CSV в список contacts_list
with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)

# наводим порядок с ФИО
new_contacts = arrange_names(contacts_list)
pprint(new_contacts)

# наводим порядок с телефонными номерами
arrange_contacts = arrange_phones(new_contacts)
pprint(arrange_contacts)

# объединяем дублирующие записи
group_contacts_list = group_contact(arrange_contacts)
pprint(group_contacts_list)

# код для записи файла в формате CSV
with open("phonebook.csv", "w", encoding="utf-8") as f:
    datawriter = csv.writer(f, delimiter=',')
    datawriter.writerows(group_contacts_list)
