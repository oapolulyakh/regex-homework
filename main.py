from pprint import pprint
import re
import csv

def open_file():
    with open("phonebook_raw.csv", encoding="utf-8") as f:
        rows = csv.reader(f, delimiter=",")
        contacts_list = list(rows)
        return contacts_list

def clear_name(contacts):
    fio = " ".join(contacts[:3]).split()
    while len(fio) < 3:
        fio.append("")
    return fio

def clear_phone(phone):
    if not phone:  # Если телефон пустой
        return ""
    addon = ""
    digits = re.sub(r'\D', '', phone)

    if 'доб' in phone.lower():
        addon_match = re.search(r'доб\.?\s*(\d+)', phone, re.IGNORECASE)
        if addon_match:
            addon = f" доб.{addon_match.group(1)}"
    if len(digits) >= 11 and digits[0] in ('7', '8'):
        main_digits = digits[1:11]
    elif len(digits) == 10:
        main_digits = digits
    else:
        main_digits = digits[-10:] if len(digits) >= 10 else ""

    if not main_digits or len(main_digits) != 10:
        return phone
    formatted = f"+7({main_digits[:3]}){main_digits[3:6]}-{main_digits[6:8]}-{main_digits[8:10]}"
    return formatted + addon

def clear_data(contacts):
    merged_contacts = {}
    for contact in contacts[1:]:
        lastname, firstname, surname = clear_name(contact)
        phone = clear_phone(contact[5])
        organization = contact[3]
        position = contact[4]
        email = contact[6]
        key = (lastname, firstname)

        if key not in merged_contacts:
            merged_contacts[key] = {
                'lastname': lastname,
                'firstname': firstname,
                'surname': surname,
                'organization': organization,
                'position': position,
                'phone': phone,
                'email': email
            }
        else:
            existing = merged_contacts[key]
            if not existing['surname'] and surname:
                existing['surname'] = surname
            if not existing['organization'] and organization:
                existing['organization'] = organization
            if not existing['position'] and position:
                existing['position'] = position
            if not existing['phone'] and phone:
                existing['phone'] = phone
            if not existing['email'] and email:
                existing['email'] = email
        result = [contacts[0]]

    for contact_data in merged_contacts.values():
        result.append([
            contact_data['lastname'],
            contact_data['firstname'],
            contact_data['surname'],
            contact_data['organization'],
            contact_data['position'],
            contact_data['phone'],
            contact_data['email']
        ])

    return result

def load_csv_result(contact):
    with open("phonebook.csv", "w", encoding="utf-8") as f:
        datawriter = csv.writer(f, delimiter=',')
        datawriter.writerows(contact)

if __name__ == "__main__":
    contacts = open_file()
    new_contacts = clear_data(contacts)
    load_csv_result(new_contacts)







