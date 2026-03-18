import os
import shutil
import json


def load_rules():
    with open("folders.json", "r") as f:
        return json.load(f)


def sort_folder(path, log_callback=None, progress_callback=None):

    rules = load_rules()

    # 👉 папки из JSON (их не трогаем)
    protected_folders = set(rules.keys())

    # 👉 дополнительные папки, которые лучше не трогать
    ignore_folders = {".git", "__pycache__", "node_modules"}

    items = os.listdir(path)
    total = len(items)

    for i, file in enumerate(items):

        full_path = os.path.join(path, file)

        # =====================
        # 📁 ОБРАБОТКА ПАПОК
        # =====================
        if os.path.isdir(full_path):

            # ❗ пропускаем защищённые папки
            if file in protected_folders or file in ignore_folders:
                continue

            target = os.path.join(path, "folders")

            if not os.path.exists(target):
                os.mkdir(target)

            shutil.move(full_path, os.path.join(target, file))

            if log_callback:
                log_callback(f"{file} → folders")

            continue

        # =====================
        # 📄 ОБРАБОТКА ФАЙЛОВ
        # =====================
        ext = os.path.splitext(file)[1].lower()

        moved = False

        for folder, extensions in rules.items():

            # пропускаем правило для папок
            if folder == "folders":
                continue

            if ext in extensions:

                target = os.path.join(path, folder)

                if not os.path.exists(target):
                    os.mkdir(target)

                shutil.move(full_path, os.path.join(target, file))

                moved = True

                if log_callback:
                    log_callback(f"{file} → {folder}")

                break

        if not moved and log_callback:
            log_callback(f"{file} → skipped")

        # =====================
        # 📊 ПРОГРЕСС
        # =====================
        if progress_callback and total > 0:
            progress_callback((i + 1) / total)