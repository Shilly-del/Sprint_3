import datetime


class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {
            "чипсы": 50,
            "кола": 100,
            "печенье": 45,
            "молоко": 55,
            "кефир": 70,
        }
        self.__tax_rate = {
            "чипсы": 20,
            "кола": 20,
            "печенье": 20,
            "молоко": 10,
            "кефир": 10,
        }

    @property
    def name_items(self):
        return self.__name_items

    @property
    def number_items(self):
        return self.__number_items

    def add_item_to_cheque(self, name):
        try:
            if len(name) == 0 or len(name) > 40:
                raise ValueError(
                    "Нельзя добавить товар, если в его названии нет символов или их больше 40"
                )
            if name not in self.__item_price:
                raise NameError("Позиция отсутствует в товарном справочнике")
            self.__name_items.append(name)
            self.__number_items += 1
        except Exception as e:
            print(e)

    def delete_item_from_check(self, name):
        try:
            if name not in self.__name_items:
                raise NameError("'Позиция отсутствует в чеке'")
            self.name_items.remove(name)
            self.__number_items -= 1
        except Exception as e:
            print(e)

    def check_amount(self):
        self.total = []
        try:
            for self.name in self.__name_items:
                self.total.append(self.__item_price[self.name])
            if len(self.total) > 10:
                self.total = sum(self.total) * 0.9
            else:
                self.total = sum(self.total)
        except Exception as e:
            print(e)
        return self.total

    def twenty_percent_tax_calculation(self):
        self.total = []
        self.twenty_percent_tax = []
        try:
            for self.name in self.__name_items:
                if self.__tax_rate[self.name] == 20:
                    self.total.append(self.__item_price[self.name])
                    self.twenty_percent_tax.append(self.name)
            if len(self.total) > 10:
                self.total = sum(self.total) * 0.9
            else:
                self.total = sum(self.total)
        except Exception as e:
            print(e)
        return self.total * 0.2

    def ten_percent_tax_calculation(self):
        self.total = []
        self.ten_percent_tax = []
        try:
            for self.name in self.__name_items:
                if self.__tax_rate[self.name] == 10:
                    self.total.append(self.__item_price[self.name])
                    self.ten_percent_tax.append(self.name)
            if len(self.total) > 10:
                self.total = sum(self.total) * 0.9
            else:
                self.total = sum(self.total)
        except Exception as e:
            print(e)
        return self.total * 0.1

    def total_max(self):
        return (
            self.twenty_percent_tax_calculation() + self.ten_percent_tax_calculation()
        )

    @staticmethod
    def get_telephone_number(telephone_number):
        try:
            full_telephone_number = f"+7{(telephone_number)}"
            if not int(telephone_number):
                raise ValueError("Необходимо ввести цифры")
            if len(str(telephone_number)) != 10:
                raise ValueError('Необходимо ввести 10 цифр после "+7"')
        except Exception as e:
            print(e)
        return full_telephone_number

    @staticmethod
    def get_date_and_time():
        date_and_time = []
        now = datetime.datetime.now()
        date = [
            ["часы", (lambda x: x.hour)(now)],
            ["минуты", (lambda x: x.minute)(now)],
            ["день", (lambda x: x.day)(now)],
            ["месяц", (lambda x: x.month)(now)],
            ["год", (lambda x: x.year)(now)],
        ]
        for d in date:
            date_and_time.append(f"{d[0]} : {d[1]}")
        return date_and_time
