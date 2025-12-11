
class CustomCsvWriter:
    def __init__(self, file_path, delimiter=","):
        self.file_path = file_path
        self.delimiter = delimiter

    def _escape_field(self, field):
        needs_quotes = ("," in field or '"' in field or "\n" in field)

        if '"' in field:
            field = field.replace('"', '""')

        if needs_quotes:
            field = f'"{field}"'

        return field

    def write(self, rows):
        with open(self.file_path, "w", encoding="utf-8") as f:
            for row in rows:
                escaped = [self._escape_field(str(x)) for x in row]
                line = self.delimiter.join(escaped)
                f.write(line + "\n")
