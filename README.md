Умный организатор файлов с автоматической сортировкой по типам и датам создания.
Написан на Python с использованием стандартных библиотек.


❗️❗️❗️ПРИМЕЧАНИЕ:

Перед первым применением лучше использовать флаг --dry-run, чтобы сделать предпросмотр.
Скрипт модифицирует текущую файловую систему!


✨ Особенности:

    📂 Сортировка по типам - автоматическое распределение по категориям (изображения, документы, код и т.д.)

    📅 Сортировка по датам - организация файлов по году и месяцу создания

    🔍 Режим предпросмотра - просмотр изменений без реального перемещения файлов

    📊 Детальное логирование - полный отчет о всех операциях

    🛡️ Безопасное перемещение - обработка дубликатов и ошибок доступа

Требования:

    Python 3.7 или выше

    Только стандартные библиотеки (внешние зависимости не требуются)


📖 Базовые команды:

# Сортировка по типам файлов (по умолчанию)
python main.py /path/to/folder

# Сортировка по датам создания
python main.py /path/to/folder --by-date

# Режим предпросмотра (без реального перемещения)
python main.py /path/to/folder --dry-run

# Комбинирование опций
python main.py /path/to/folder --by-date --dry-run


Примеры:

Исходная структура:

 messy_folder/
 ├── photo.jpg
 ├── document.pdf
 ├── script.py
 ├── archive.zip
 └── music.mp3

После сортировки по типам:

 messy_folder/
 ├── images/
 │   └── photo.jpg
 ├── documents/
 │   └── document.pdf
 ├── code/
 │   └── script.py
 ├── archives/
 │   └── archive.zip
 ├── audio/
 │   └── music.mp3
 └── organizer.log

После сортировки по датам:
text

 messy_folder/
 ├── 2024/
 │   ├── 01/
 │   │   ├── photo.jpg
 │   │   └── document.pdf
 │   └── 02/
 │       └── script.py
 ├── 2023/
 │   └── 12/
 │       └── archive.zip
 └── organizer.log


 ⚙️ Поддерживаемые форматы:

Категория	     Форматы
📷 Images	    .jpg, .jpeg, .png, .gif, .bmp, .svg, .webp
📄 Documents	.pdf, .doc, .docx, .txt, .rtf, .xlsx, .pptx
📦 Archives	    .zip, .rar, .7z, .tar, .gz, .bz2
💻 Code	        .py, .js, .html, .css, .java, .cpp, .c, .php, .json
🎵 Audio	    .mp3, .wav, .flac, .aac, .ogg
🎬 Video	    .mp4, .avi, .mkv, .mov, .wmv, .flv
❓ Other	        Все остальные форматы