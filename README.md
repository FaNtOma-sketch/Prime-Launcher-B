# Prime-Run Launcher - Installation Guide

## Installing Dependencies

```bash
sudo pacman -S python-pyqt5
```

## Installing the Script

1. Copy the `prime-launcher.py` file to a convenient location:
```bash
mkdir -p ~/.local/bin
cp prime-launcher.py ~/.local/bin/
chmod +x ~/.local/bin/prime-launcher.py
```

2. Create a desktop file to launch from the application menu (optional):
```bash
cat > ~/.local/share/applications/prime-launcher.desktop << 'EOF'
[Desktop Entry]
Name=Prime-Run Launcher
Comment=Launch applications via NVIDIA GPU
Exec=python3 ~/.local/bin/prime-launcher.py
Icon=nvidia-settings
Terminal=false
Type=Application
Categories=Utility;
StartupWMClass=Prime-Run Launcher
EOF
```

## Usage

### Launch from terminal:
```bash
python3 ~/.local/bin/prime-launcher.py
```

### Launch from application menu:
After creating the desktop file, the application will appear in the menu as "Prime-Run Launcher"

### Bind to a hotkey:
You can configure launching via a hotkey in your desktop environment settings.

## Usage Examples

After launching the program, enter the application name:
- `steam` - for Steam
- `lutris` - for Lutris
- `minecraft-launcher` - for Minecraft
- `blender` - for Blender
- etc.

Press Enter or click the "Launch" button to run.

## Features

- Minimalist interface
- Automatic application launch via prime-run
- No console window opens
- Window automatically closes after launching application
- Window is centered on screen
- English/Russian language switcher (EN button in top-right corner)
- Respects system cursor theme
- Proper taskbar/panel display with correct icon

## New Features

### Language Switcher
- Click the "RU" button (in English mode) or "EN" button (in Russian mode) in the top-right corner to switch languages
- The interface will update immediately

### Fixed Issues
- Application now displays correctly in taskbar/panel with proper name and icon
- Uses system cursor theme instead of default cursor
- Proper window class for better desktop integration

---

# Prime-Run Launcher - Инструкция по установке

## Установка зависимостей

```bash
sudo pacman -S python-pyqt5
```

## Установка скрипта

1. Скопируйте файл `prime-launcher.py` в удобное место:
```bash
mkdir -p ~/.local/bin
cp prime-launcher.py ~/.local/bin/
chmod +x ~/.local/bin/prime-launcher.py
```

2. Создайте desktop-файл для запуска из меню (опционально):
```bash
cat > ~/.local/share/applications/prime-launcher.desktop << 'EOF'
[Desktop Entry]
Name=Prime-Run Launcher
Comment=Запуск приложений через NVIDIA GPU
Exec=python3 ~/.local/bin/prime-launcher.py
Icon=nvidia-settings
Terminal=false
Type=Application
Categories=Utility;
StartupWMClass=Prime-Run Launcher
EOF
```

## Использование

### Запуск из терминала:
```bash
python3 ~/.local/bin/prime-launcher.py
```

### Запуск из меню приложений:
После создания desktop-файла приложение появится в меню под названием "Prime-Run Launcher"

### Привязка к горячей клавише:
Вы можете настроить запуск через горячую клавишу в настройках вашего окружения рабочего стола.

## Примеры использования

После запуска программы введите название приложения:
- `steam` - для Steam
- `lutris` - для Lutris
- `minecraft-launcher` - для Minecraft
- `blender` - для Blender
- и т.д.

Нажмите Enter или кнопку "Launch"/"Войти" для запуска.

## Особенности

- Минималистичный интерфейс
- Автоматический запуск приложений через prime-run
- Консоль не открывается
- Окно автоматически закрывается после запуска приложения
- Окно центрируется на экране
- Переключатель языка английский/русский (кнопка в правом верхнем углу)
- Использует системную тему курсора
- Корректное отображение в панели задач с правильной иконкой

## Новые возможности

### Переключатель языка
- Нажмите кнопку "RU" (в английском режиме) или "EN" (в русском режиме) в правом верхнем углу для смены языка
- Интерфейс обновится мгновенно

### Исправленные проблемы
- Приложение теперь корректно отображается в панели задач с правильным именем и иконкой
- Использует системную тему курсора вместо стандартного
- Правильный класс окна для лучшей интеграции с рабочим столом
