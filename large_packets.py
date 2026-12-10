import logging

def load_lengths(path):
    with open(path, "r", encoding="utf-8") as file:
        valid_lengths = []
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
            valid_lengths.append(length)

        return valid_lengths


print(load_lengths("packet_lengths.txt"))
