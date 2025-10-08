# дополнительное задание не делала, поэтому import datetime убрала
class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}

    # 1. Геттеры
    @property
    def name_items(self):
        return self.__name_items

    @property
    def number_items(self):
        return self.__number_items

    # 2. Добавление товара в чек
    def add_item_to_cheque(self, name):
        if len(name) == 0 or len(name) > 40:
            raise ValueError('Нельзя добавить товар, если в его названии нет символов или их больше 40')
        
        if name not in self.__item_price:
            raise NameError('Позиция отсутствует в товарном справочнике')
        
        self.__name_items.append(name)
        self.__number_items += 1

    # 3. Удаление товара из чека
    def delete_item_from_check(self, name):
        if name not in self.__name_items:
            raise NameError('Позиция отсутствует в чеке')
        
        self.__name_items.remove(name)
        self.__number_items -= 1

    # 4. Расчет общей стоимости товаров
    def check_amount(self):
        total = []
        for item in self.__name_items:
            total.append(self.__item_price[item])
        
        total_sum = sum(total)
        
        # Если товаров больше 10, применяем скидку 10%
        if self.__number_items > 10:
            total_sum *= 0.9
        
        return total_sum

    # 5. Расчет НДС для товаров со ставкой 20%
    def twenty_percent_tax_calculation(self):
        twenty_percent_tax = []
        total = []
        
        for item in self.__name_items:
            if self.__tax_rate[item] == 20:
                twenty_percent_tax.append(item)
                total.append(self.__item_price[item])
        
        if not total:
            return 0
        
        total_taxable_amount = sum(total)
        
        # Если товаров больше 10, учитываем скидку 10%
        if self.__number_items > 10:
            total_taxable_amount *= 0.9
        
        return total_taxable_amount * 0.2

    # 6. Расчет НДС для товаров со ставкой 10%
    def ten_percent_tax_calculation(self):
        ten_percent_tax = []
        total = []
        
        for item in self.__name_items:
            if self.__tax_rate[item] == 10:
                ten_percent_tax.append(item)
                total.append(self.__item_price[item])
        
        if not total:
            return 0
        
        total_taxable_amount = sum(total)
        
        # Если товаров больше 10, учитываем скидку 10%
        if self.__number_items > 10:
            total_taxable_amount *= 0.9
        
        return total_taxable_amount * 0.1

    # 7. Общая сумма налогов
    def total_tax(self):
        return self.ten_percent_tax_calculation() + self.twenty_percent_tax_calculation()

    # 8. Возврат номера телефона покупателя
    @staticmethod
    def get_telephone_number(telephone_number):
        try:
            phone_int = int(telephone_number)
        except (ValueError):
            raise ValueError('Необходимо ввести цифры')
    
        phone_str = str(phone_int)
        if len(phone_str) != 10: # проверяем, что покупатель ввёл 10 цифр
            raise ValueError('Необходимо ввести 10 цифр после "+7"')
    
        return f'+7{phone_int}'
    

# Тестирование работы программы
cashier = OnlineSalesRegisterCollector()

# Добавление товаров в чек
cashier.add_item_to_cheque('молоко')
cashier.add_item_to_cheque('печенье')

print(f"Товары: {cashier.name_items}")  # Вывели товары, которые добавлены в чек - Товары: ['молоко', 'печенье']
print(f"Количество: {cashier.number_items}")  # Вывели количество добавленных в чек товаров - Количество: 2
print(f"Сумма: {cashier.check_amount()}")  # Вывели сумму добавленных в чек товаров - Сумма: 100
print(f"НДС 20%: {cashier.twenty_percent_tax_calculation()}") # Вывели НДС для товаров со ставкой 20% - 9.0
print(f"НДС 10%: {cashier.ten_percent_tax_calculation()}") # Вывели НДС для товаров со ставкой 10% - 5.5
print(f"Общая сумма налогов: {cashier.total_tax()}") # Вывели общую сумму налогов - Общая сумма налогов: 14.5

# Удаление товара из чека и проверка состояния чека
cashier.delete_item_from_check('печенье')

print(f"Товары: {cashier.name_items}") # Товары: ['молоко']
print(f"Количество: {cashier.number_items}") # Количество: 1
print(f"Сумма: {cashier.check_amount()}") # Сумма: 55
print(f"НДС 20%: {cashier.twenty_percent_tax_calculation()}") # 0
print(f"НДС 10%: {cashier.ten_percent_tax_calculation()}") # 5.5
print(f"Общая сумма налогов: {cashier.total_tax()}") # Общая сумма налогов: 5.5

# Возврат номера телефона покупателя
print(cashier.get_telephone_number(9123456789)) # +79123456789