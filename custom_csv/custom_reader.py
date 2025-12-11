
class CustomCsvReader:
    def __init__(self, file_path, delimiter=","):
        self.file_path = file_path
        self.delimiter = delimiter
        self.file = open(file_path, "r", encoding="utf-8")
        self.buffer = ""

    def __iter__(self):
        return self

    def __next__(self):
        row = []
        field = []
        inside_quotes = False

        while True:
            ch = self.file.read(1)

            if not ch:
                if field or row:
                    row.append("".join(field))
                    return row
                else:
                    self.file.close()
                    raise StopIteration

            if ch == '"':
                if inside_quotes:
                    next_char = self.file.read(1)
                    if next_char == '"':
                        field.append('"')
                    else:
                        inside_quotes = False
                        if next_char:
                            if next_char == self.delimiter:
                                row.append("".join(field))
                                field = []
                            elif next_char == "\n":
                                row.append("".join(field))
                                return row
                            else:
                                field.append(next_char)
                else:
                    inside_quotes = True
                continue

            if ch == self.delimiter and not inside_quotes:
                row.append("".join(field))
                field = []
                continue

            if ch == "\n" and not inside_quotes:
                row.append("".join(field))
                return row

            field.append(ch)
