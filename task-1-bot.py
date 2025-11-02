# hw-04 & hw-05 Tasks 4.
# Продовження завдання з написання бота.

from collections import UserDict

class Field:
    def __init__(self, value):
        """
        Ініціалізує поле зі значенням.
        """
        self.value = value

    def __str__(self):
        """
        Повертає строкове представлення значення поля.
        """
        return str(self.value)

class Name(Field):
    """
    Клас Name успадковує від Field і представляє ім'я контакту.
    Наразі не має додаткової логіки валідації.
    """
    pass

class Phone(Field):
    def __init__(self, value):
        """
        Ініціалізує номер телефону та виконує його валідацію.
        """
        self._validate(value)
        super().__init__(value)

    def _validate(self, value):
        """
        Приватний метод для валідації номера телефону.
        Номер телефону має бути рядком з 10 цифр.
        """
        if not (isinstance(value, str) and value.isdigit() and len(value) == 10):
            raise ValueError("Phone number must be a string of 10 digits")

class Record:
    def __init__(self, name):
        """
        Ініціалізує запис контакту з ім'ям та порожнім списком телефонів.
        """
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone):
        """
        Додає номер телефону до списку телефонів контакту.
        """
        phone_obj = Phone(phone)
        self.phones.append(phone_obj)

    def remove_phone(self, phone):
        """
        Видаляє номер телефону зі списку телефонів контакту.
        """
        self.phones = [p for p in self.phones if p.value != phone]

    def edit_phone(self, old_phone, new_phone):
        """
        Редагує існуючий номер телефону, замінюючи old_phone на new_phone.
        Повертає True, якщо телефон знайдено та відредаговано, інакше False.
        """
        for idx, p in enumerate(self.phones):
            if p.value == old_phone:
                self.phones[idx] = Phone(new_phone)
                return True
        return False

    def find_phone(self, phone):
        """
        Знаходить об'єкт Phone за його значенням.
        Повертає об'єкт Phone, якщо знайдено, інакше None.
        """
        for p in self.phones:
            if p.value == phone:
                return p
        return None

    def __str__(self):
        """
        Повертає строкове представлення запису контакту.
        """
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"

class AddressBook(UserDict):
    def add_record(self, record):
        """
        Додає запис (Record) до адресної книги.
        Ключем є ім'я контакту, значенням - об'єкт Record.
        """
        self.data[record.name.value] = record

    def find(self, name):
        """
        Знаходить запис контакту за ім'ям.
        Повертає об'єкт Record, якщо знайдено, інакше None.
        """
        return self.data.get(name)

    def delete(self, name):
        """
        Видаляє запис контакту за ім'ям.
        """
        if name in self.data:
            del self.data[name]

# Приклад виконання коду:
if __name__ == "__main__":
    # Створення нової адресної книги
    book = AddressBook()

    # Створення запису для John
    john_record = Record("John")
    john_record.add_phone("1234567890")
    john_record.add_phone("5555555555")
    book.add_record(john_record)

    # Створення та додавання нового запису для Jane
    jane_record = Record("Jane")
    jane_record.add_phone("9876543210")
    book.add_record(jane_record)

    # Виведення всіх записів у книзі
    print("Всі записи в адресній книзі:")
    for name, record in book.data.items():
        print(record)

    # Знаходження та редагування телефону John
    john = book.find("John")
    if john:
        john.edit_phone("1234567890", "1112223333")
        print(f"\nВідредагований телефон John: {john}")

    # Пошук конкретного телефону у записі John
    found_phone = john.find_phone("5555555555")
    if found_phone:
        print(f"Знайдений телефон John: {found_phone}")

    # Видалення телефону у John
    john.remove_phone("5555555555")
    print(f"Телефон John після видалення: {john}")

    # Видалення запису Jane
    book.delete("Jane")
    print("\nАдресна книга після видалення Jane:")
    for name, record in book.data.items():
        print(record)
