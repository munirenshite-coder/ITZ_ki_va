import csv
import os
from datetime import datetime

# название папки, где должны лежать исходные файлы
DATA_DIR = "data"

def get_working_files(directory):
    if not os.path.exists(directory):
        # если папки нет, создаем её автоматически
        os.makedirs(directory)
        print(
            f"Папка '{directory}' не была найдена и создана автоматически. Положите туда файлы!"
        )
        return []

    all_files = os.listdir(directory)
    csv_files = []

    for file in all_files:
        if file.lower().endswith(".csv") and "summary" not in file.lower():
            # сохраняем полный путь к файлу, чтобы его можно было открыть
            csv_files.append(os.path.join(directory, file))

    return csv_files


def create_summary_csv():
    # 1. Получаем файлы из нашей папки данных
    working_files = get_working_files(DATA_DIR)

    if len(working_files) < 2:
        print(
            f"Ошибка: В папке '{DATA_DIR}' должно быть минимум 2 рабочих CSV-файла."
        )
        print(f"Сейчас найдено CSV-файлов: {len(working_files)}")
        return

    file_one = working_files[0]
    file_two = working_files[1]
    print(f"Обработка первого файла: {os.path.basename(file_one)}")
    print(f"Обработка второго файла: {os.path.basename(file_two)}")

    # 2. создаем уникальное имя для результата
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_path = os.path.join(DATA_DIR, f"summary_current_year_{timestamp}.csv")

    # 3. объединяем данные
    with open(
        output_path, mode="w", encoding="utf-8-sig", newline=""
    ) as output_file:
        writer = None

        # читаем первый файл
        with open(file_one, mode="r", encoding="utf-8-sig") as f1:
            reader_one = csv.DictReader(f1, delimiter=";")
            fieldnames = reader_one.fieldnames

            if not fieldnames:
                print(f"Ошибка: Файл {file_one} пустой.")
                return

            possible_fio = ["ФИО", "Преподаватель", "ФИО преподавателя"]
            fio_exists = any(col in fieldnames for col in possible_fio)
            if not fio_exists:
                fieldnames.append("ФИО преподавателя")

            writer = csv.DictWriter(
                output_file, fieldnames=fieldnames, delimiter=";"
            )
            writer.writeheader()

            rows_count = 0
            for row in reader_one:
                if not fio_exists:
                    row["ФИО преподавателя"] = ""
                writer.writerow(row)
                rows_count += 1
            print(
                f"Из файла '{os.path.basename(file_one)}' перенесено строк: {rows_count}"
            )

        # читаем второй файл
        with open(file_two, mode="r", encoding="utf-8-sig") as f2:
            reader_two = csv.DictReader(f2, delimiter=";")

            rows_count = 0
            for row in reader_two:
                if "ФИО преподавателя" in fieldnames and (
                    "ФИО преподавателя" not in row
                ):
                    row["ФИО преподавателя"] = ""
                writer.writerow(row)
                rows_count += 1
            print(
                f"Из файла '{os.path.basename(file_two)}' перенесено строк: {rows_count}"
            )

    print(
        f"\n Результат сохранен в папку '{DATA_DIR}' под именем: {os.path.basename(output_path)}"
    )


if __name__ == "__main__":
    create_summary_csv()