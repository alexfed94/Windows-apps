# Калькулятор (Windows)

Простой калькулятор на Python + PyQt6. Собирается в `.exe` через GitHub Actions.

## 📦 Скачать готовый .exe

1. Перейдите на [страницу Actions](https://github.com/ВАШ_ЛОГИН/ВАШ_РЕПО/actions) репозитория
2. Выберите последний успешный workflow **Build Windows EXE**
3. Скачайте артефакт **Calculator-Windows**
4. Распакуйте архив — внутри `Calculator.exe`
5. Запустите двойным кликом — консоль не появляется (однооконное приложение)

> ⚠️ Windows может ругаться на неподписанный `.exe` — нажмите «Подробнее» → «Выполнить в любом случае».

## 🛠 Собрать локально

```bash
# 1. Клонировать репозиторий
git clone https://github.com/ВАШ_ЛОГИН/НАЗВАНИЕ_РЕПО.git
cd НАЗВАНИЕ_РЕПО

# 2. Установить зависимости
pip install -r requirements.txt

# 3. Собрать .exe
pyinstaller calculator.spec

# 4. Готовый файл: dist/Calculator.exe
```

## 🧪 Запуск без сборки

```bash
python calculator.py
```

## 📋 Системные требования

- Windows 10 / 11 (собранный .exe)
- Python 3.10+ (для локальной сборки)

## 📁 Состав проекта

```
calculator/
├── .github/workflows/build.yml   # GitHub Actions
├── calculator.py                  # Исходный код
├── calculator.spec                # Конфигурация PyInstaller
├── requirements.txt               # Зависимости
└── README.md                      # Этот файл
```
