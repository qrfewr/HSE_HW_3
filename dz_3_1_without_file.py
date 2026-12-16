purchase_log = ("1840e0b9d4‘Продукты‘4e4f90fcfb‘Электроника‘")
items = [item for item in purchase_log.split("‘") if item]
purchases = dict(zip(items[::2], items[1::2]))
for user_id, category in list(purchases.items())[:2]:
    print(f"{user_id} ‘{category}‘")