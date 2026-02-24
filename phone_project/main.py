from phone import Phone

def main():
    phone1 = Phone("Apple", "iPhone 14", 79900, "Черный", 128, True)
    phone2 = Phone("Samsung", "Galaxy S23", 69999, "Белый", 256, False)
    phone3 = Phone("Xiaomi", "Redmi Note 11", 17990, "Синий", 64, True)
    phone4 = Phone("Google", "Pixel 7", 59900, "Зеленый", 128, True)

    phones = [phone1, phone2, phone3, phone4]

    for phone in phones:
        print(phone)
        print("----")
        print("Полное имя:", phone.get_full_name())
        print("Наличие:", phone.check_availability())
        print("Цена до скидки:", phone.price)
        phone.apply_discount(10)  # скидка 10%
        print("Цена после скидки 10%:", phone.price)
        print("=" * 30)


if __name__ == "__main__":
    main()
    