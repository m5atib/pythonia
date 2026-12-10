import logging

with open("packet_lengths.txt", "r", encoding="utf-8") as file:
    for line_no, line in enumerate(file, start=1):
        text = line.strip()
        try:
            length = int(text)
        except ValueError:
            logging.warning(
                "Invalid length at line %d: %r",
                line_no, text
            )
            continue
        print(length)
