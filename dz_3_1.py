from pathlib import Path
purchase_log = Path(__file__).with_name("purchase_log.txt").read_text(encoding="utf-8")
items = [item for item in purchase_log.split("‘") if item]
purchases = dict(zip(items[::2], items[1::2]))
for user_id, category in list(purchases.items())[:2]:
    print(f"{user_id} ‘{category}‘")