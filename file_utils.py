import logging
import os
import shutil
from collections import defaultdict
from datetime import datetime
from pathlib import Path

from constants import CATEGORIES


def scan_directory(path: str) -> list[dict]:
    """
    Рекурсивно сканирует директорию и возвращает список файлов с метаданными.

    Args:
        path (str): Путь к директории.

    Returns:
        list[dict]: Список из словарей с метаданными о файлах.
    """
    files: list[dict] = []

    try:
        for dirpath, _, filenames in os.walk(path):
            for filename in filenames:
                if filename.startswith(".") or filename == __name__:
                    continue

                filepath = Path(dirpath) / filename

                try:
                    stat = filepath.stat()
                    files.append(
                        {
                            "path": filepath,
                            "name": filename,
                            "extension": filepath.suffix.lower(),
                            "size": stat.st_size,
                            "created_date": stat.st_birthtime,
                            "modified_date": stat.st_mtime
                        }
                    )
                except (OSError, FileNotFoundError) as e:
                    logging.error(f"Не удалось получить информацию о {e}")

    except PermissionError as e:
        logging.error(f"Ошибка прав доступа: {e}", exc_info=True)
    except Exception as e:
        logging.error(f"Ошибка: {e}", exc_info=True)

    return files


def get_file_category(extension: str) -> str:
    """
    Определяет категорию файла по его расширению.

    Args:
        extension (str): Расширение файла. (Например, ".txt").

    Returns:
        str: Название категории или other, если категория не найдена.
    """
    for category, extensions in CATEGORIES.items():
        if extension in extensions:
            return category

    return "other"


def create_category_dirs(
    base_path: Path,
    categories: list
) -> dict:
    """
    Создает поддиректории категорий в целевой директории.

    Args:
        base_path (Path): Базовая директория для создания поддиректорий.
        categories (list): Список из категорий.

    Returns:
        dict: Словарь с путями к созданным директориям.
    """
    created_dirs = dict()

    for category in categories:
        category_path = base_path / category
        try:
            category_path.mkdir(exist_ok=True)
            created_dirs[category] = category_path
        except OSError as e:
            logging.error(
                f"Не удалось создать директорию {category_path}: {e}"
            )
    return created_dirs


def organize_by_type(files: list[dict]) -> dict[str, list]:
    """
    Группирует файлы по категориям.

    Args:
        files (list[dict]): Список с метаданными файлов.

    Returns:
        dict[str, list]: Словарь, категория: список из файлов.
    """
    categorized_files = defaultdict(list)

    for file_info in files:
        category = get_file_category(file_info["extension"])
        categorized_files[category].append(file_info)

    return categorized_files


def organize_by_date(files: list[dict]) -> dict[int, dict[int, list]]:
    """
    Группирует файлы по дате создания (год/месяц).

    Args:
        files (list[dict]): Список из метаданных файла.

    Returns:
        dict[int, dict[int, list]]: Возвращает результат в виде словаря.
    """
    dated_files: dict[int, dict[int, list]] = {}

    for file_info in files:
        created_date = datetime.fromtimestamp(file_info["created_date"])
        year = created_date.year
        month = created_date.month

        if year not in dated_files:
            dated_files[year] = {}

        if month not in dated_files[year]:
            dated_files[year][month] = []

        dated_files[year][month].append(file_info)

    return dated_files


def move_file(
    file_info: dict,
    destination_folder: Path,
    dry_run: bool = False
) -> bool:
    """
    Безопасно перемещает файл в целевую директорию.

    Args:
        file_info (dict): Метаданные о файле.
        destination_folder (Path): Целевая директория.
        dry_run (bool): Режим предпросмотра без реального перемещения.

    Returns:
        bool: Возвращает true в случае успеха, иначе false.
    """
    source_path = file_info["path"]
    filename = file_info["name"]
    destination_path = destination_folder / filename

    try:
        counter = 1
        while destination_path.exists():
            name_parts = filename.rsplit(".", 1)

            if len(name_parts) == 2:
                new_name = f"{name_parts[0]}_{counter}.{name_parts[1]}"
            else:
                new_name = f"{name_parts[0]}_{counter}"

            destination_path = destination_folder / new_name
            counter += 1

        if dry_run:
            logging.info(
                f"Режим предпросмотра: {source_path} -> {destination_path}"
            )
            return True
        else:
            shutil.move(str(source_path), str(destination_path))
            logging.info(f"Перемещено: {source_path} -> {destination_path}")
            return True

    except Exception as e:
        logging.error(
            f"Возникла ошибка во время перемещения файла: {e}",
            exc_info=True
        )
        return False
