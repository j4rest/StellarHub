import json
import os
import re

# 1. Исправляем i18n.py - убираем пробелы в CODES и добавляем uk
with open('stellarhub/i18n.py', 'r', encoding='utf-8') as f:
    content = f.read()

content = re.sub(r'CODES\s*=\s*\([^)]+\)', 'CODES = ("en", "es", "pt", "it", "fr", "zh", "ja", "ru", "uk")', content)

with open('stellarhub/i18n.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("✅ i18n.py исправлен")

# 2. Добавляем uk в i18n.js
with open('stellarhub/ui/js/i18n.js', 'r', encoding='utf-8') as f:
    content = f.read()

if "['uk', 'Українська'" not in content:
    content = content.replace(
        "['ru', 'Русский', 'Russian', 'ru-RU'],\n];",
        "['ru', 'Русский', 'Russian', 'ru-RU'],\n  ['uk', 'Українська', 'Ukrainian', 'uk-UA'],\n];"
    )
    with open('stellarhub/ui/js/i18n.js', 'w', encoding='utf-8') as f:
        f.write(content)

print("✅ i18n.js исправлен")

# 3. Добавляем флаг uk в shell.js
with open('stellarhub/ui/js/shell.js', 'r', encoding='utf-8') as f:
    content = f.read()

if "uk: () =>" not in content:
    content = content.replace(
        "ru: () => '<rect width=\"30\" height=\"6.67\" fill=\"#fff\"/><rect y=\"6.67\" width=\"30\" height=\"6.67\" fill=\"#0039A6\"/><rect y=\"13.33\" width=\"30\" height=\"6.67\" fill=\"#D52B1E\"/>',\n};",
        "ru: () => '<rect width=\"30\" height=\"6.67\" fill=\"#fff\"/><rect y=\"6.67\" width=\"30\" height=\"6.67\" fill=\"#0039A6\"/><rect y=\"13.33\" width=\"30\" height=\"6.67\" fill=\"#D52B1E\"/>',\n  uk: () => '<rect width=\"30\" height=\"10\" fill=\"#0057B7\"/><rect y=\"10\" width=\"30\" height=\"10\" fill=\"#FFDD00\"/>',\n};"
    )
    with open('stellarhub/ui/js/shell.js', 'w', encoding='utf-8') as f:
        f.write(content)

print("✅ shell.js исправлен")

# 4. Убираем пробелы в конце ключей и значений во всех JSON-файлах в uk/
uk_dir = 'stellarhub/ui/i18n/uk'
if os.path.exists(uk_dir):
    for filename in os.listdir(uk_dir):
        if filename.endswith('.json'):
            filepath = os.path.join(uk_dir, filename)
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                
                # Убираем пробелы в конце ключей и значений
                fixed_data = {}
                for key, value in data.items():
                    fixed_key = key.rstrip()
                    fixed_value = value.rstrip() if isinstance(value, str) else value
                    fixed_data[fixed_key] = fixed_value
                
                with open(filepath, 'w', encoding='utf-8') as f:
                    json.dump(fixed_data, f, ensure_ascii=False, indent=2)
            except Exception as e:
                print(f"⚠️ Ошибка в {filename}: {e}")

print("✅ JSON-файлы в uk/ очищены от пробелов")

# 5. Удаляем старый bundle
bundle_path = 'stellarhub/ui/i18n/_bundle/uk.json'
if os.path.exists(bundle_path):
    os.remove(bundle_path)
    print("✅ Старый bundle удалён")

print("\n🎉 Все исправления применены! Теперь запустите: py run.py")