import csv
import logging


def sum_bytes_by_source(path):
    items = {}
    with open(path, newline="", encoding="utf-8") as file:
        for line_no, row in enumerate(csv.DictReader(file), start=2):
            try:
                converted = int(row["bytes"])
                if converted < 0:
                    logging.warning(
                        "Negative bytes value at line %d: %r",
                        line_no, row["bytes"]
                    )
                    continue
            except ValueError:
                logging.warning(
                    "Invalid bytes value at line %d: %r",
                    line_no, row["bytes"]
                )
                continue
            items[row["src_ip"]] = items.get(row["src_ip"], 0) + converted
    return items


print(sum_bytes_by_source("flows_basics.csv"))
