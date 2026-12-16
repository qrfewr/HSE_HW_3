import re
from pathlib import Path


base_dir = Path(__file__).parent
purchase_log = (base_dir / "purchase_log.txt").read_text(encoding="utf-8")
purchase_items = purchase_log.strip().strip("‘").split("‘")
purchases = dict(zip(purchase_items[::2], purchase_items[1::2]))

with (
    (base_dir / "visit_log.csv").open(encoding="utf-8") as visits,
    (base_dir / "funnel.csv").open("w", encoding="utf-8") as funnel,
):
    funnel.write("user_id,source,category\n")

    for line in visits:
        line = line.strip()
        if not line:
            continue

        user_id, source = [item.strip() for item in re.split("[,;]", line.rstrip(";"))]
        if user_id in purchases:
            funnel.write(f"{user_id},{source},{purchases[user_id]}\n")
