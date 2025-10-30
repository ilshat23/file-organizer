import logging
import sys
from pathlib import Path

import file_utils as fu


def setup_logging(log_level: str = "INFO", log_file: str | None = None):
    """
    Настраивает систему логирования.

    Args:
        log_level (str): Выставляет уровень логгирования.
        log_file (str): Файл, куда будут записываться логи.
        В случае отсутствия такового, логи будут выводиться на консоль.
    """
    log_format = "%(asctime)s %(levelname)s %(message)s"

    if log_file:
        log_path = Path(log_file)
        log_path.parent.mkdir(parents=True, exist_ok=True)
        logging.basicConfig(
            level=getattr(logging, log_level.upper()),
            format=log_format,
            handlers=[
                logging.FileHandler(log_file, encoding="utf-8"),
                logging.StreamHandler()
            ]
        )
    else:
        logging.basicConfig(
            level=getattr(logging, log_level.upper()),
            format=log_format,
            handlers=[logging.StreamHandler()]
        )


def get_report(
    files_count: int,
    moved_count: int,
    error_count: int,
    dry_run: bool = False,
    by_date: bool = False,
    log_file: str | None = None
):
    logging.info("=" * 50)
    logging.info(
        f"Организация файлов по {'по дате' if by_date else 'по категориям'} "
        "завершена, статистика:"
    )
    logging.info(
        f"Обработано файлов {files_count}\n"
        f"Файлов перемещено: {moved_count}\n"
        f"Ошибок: {error_count}\n"
        f"Режим предпросмотра: {'Да' if dry_run else 'Нет'}"
    )

    if log_file:
        logging.info(f"Подробности в лог-файле: {log_file}")


def organize_by_type_mode(
    files: list[dict],
    base_path: Path,
    dry_run: bool = False
) -> tuple[int, int]:
    """
    Организует файловую структуру согласно категориям.

    Args:
        files (list[dict]): Список с метаданными каждого файла.
        base_path (Path): Базовая директория.
        dry_run (bool): Режим предпросмотра.

    Returns:
        tuple[int, int]: Возвращает количество перемещенных файлов/ошибок.
    """
    categorized_files = fu.organize_by_type(files=files)
    categories = list(categorized_files.keys())
    dirs = fu.create_category_dirs(
        base_path=base_path,
        categories=categories
    )

    moved_count = 0
    error_count = 0

    for category, file_list in categorized_files.items():
        logging.info(
            f"Обрабатываем категорию: {category}, "
            f"количество файлов: {len(file_list)}"
        )
        for file_info in file_list:
            success = fu.move_file(
                file_info=file_info,
                destination_folder=dirs[category],
                dry_run=dry_run
            )

            if success:
                moved_count += 1
            else:
                error_count += 1

    return moved_count, error_count


def organize_by_date_mode(
    files: list[dict],
    base_path: Path,
    dry_run: bool = False
) -> tuple[int, int]:
    """
    Организует файловую структуру согласно категориям.

    Args:
        files (list[dict]): Список с метаданными каждого файла.
        base_path (Path): Базовая директория.
        dry_run (bool): Режим предпросмотра.

    Returns:
        tuple[int, int]: Возвращает количество перемещенных файлов/ошибок.
    """

    dated_files = fu.organize_by_date(files=files)

    moved_count = 0
    error_count = 0

    for year, months in dated_files.items():
        for month, file_list in months.items():
            date_folder = base_path / str(year) / f"{month:02d}"
            date_folder.mkdir(parents=True, exist_ok=True)

            logging.info(
                f"Обрабатываем {year}-{month:02d}: {len(file_list)} файлов"
            )

            for file_info in file_list:
                success = fu.move_file(
                    file_info=file_info,
                    destination_folder=date_folder,
                    dry_run=dry_run
                )

                if success:
                    moved_count += 1
                else:
                    error_count += 1

    return moved_count, error_count


def main():
    log_file = "organizer.log"
    setup_logging(log_file=log_file)

    if len(sys.argv) < 2:
        logging.error(
            "Обязательно нужно указать путь до директории.\nМожно "
            "указать опциональные аргументы: --dry-run и/или --date-sort\n"
            "Пример: python main.py <путь> --dry-run --by-date"
        )
        sys.exit(1)

    dry_run = "--dry-run" in sys.argv
    by_date = "--by-date" in sys.argv

    path = sys.argv[1]
    base_path = Path(path)
    files = fu.scan_directory(path=path)
    total_files = len(files)

    logging.info(f"Найдено файлов: {total_files}")

    if by_date:
        moved_count, error_count = organize_by_date_mode(
            files=files,
            base_path=base_path,
            dry_run=dry_run
        )
    else:
        moved_count, error_count = organize_by_type_mode(
            files=files,
            base_path=base_path,
            dry_run=dry_run
        )

    get_report(
        files_count=total_files,
        moved_count=moved_count,
        error_count=error_count,
        dry_run=dry_run,
        by_date=by_date,
        log_file=log_file
    )


if __name__ == "__main__":
    main()
