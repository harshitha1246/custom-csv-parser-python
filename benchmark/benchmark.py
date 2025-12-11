
import timeit
import csv
from custom_csv.custom_reader import CustomCsvReader
from custom_csv.custom_writer import CustomCsvWriter

TEST_FILE = "test_data.csv"
OUT_FILE = "out_custom.csv"
OUT_STD_FILE = "out_std.csv"

def benchmark_reader():
    return timeit.timeit(
        stmt="list(CustomCsvReader(TEST_FILE))",
        globals=globals(),
        number=1
    )

def benchmark_std_reader():
    return timeit.timeit(
        stmt="list(csv.reader(open(TEST_FILE)))",
        globals=globals(),
        number=1
    )

def benchmark_writer():
    rows = list(csv.reader(open(TEST_FILE)))
    return timeit.timeit(
        stmt="CustomCsvWriter(OUT_FILE).write(rows)",
        globals=globals(),
        number=1
    )

def benchmark_std_writer():
    rows = list(csv.reader(open(TEST_FILE)))
    return timeit.timeit(
        stmt="csv.writer(open(OUT_STD_FILE, 'w')).writerows(rows)",
        globals=globals(),
        number=1
    )

if __name__ == "__main__":
    print("Custom Reader:", benchmark_reader())
    print("Stdlib Reader:", benchmark_std_reader())
    print("Custom Writer:", benchmark_writer())
    print("Stdlib Writer:", benchmark_std_writer())
