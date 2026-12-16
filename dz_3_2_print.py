import re
from io import StringIO


purchase_log = "1840e0b9d4‘Продукты‘4e4f90fcfb‘Электроника‘"
visit_log = """1840e0b9d4,other;
4e4f90fcfb,context;
"""

purchase_items = purchase_log.strip().strip("‘").split("‘")
purchases = dict(zip(purchase_items[::2], purchase_items[1::2]))

print("user_id,source,category")

with StringIO(visit_log) as visits:
    for line in visits:
        line = line.strip()
        if not line:
            continue

        user_id, source = [item.strip() for item in re.split("[,;]", line.rstrip(";"))]
        if user_id in purchases:
            print(f"{user_id},{source},{purchases[user_id]}")
