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
StartupWMClass=prime-launcher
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

## How to Use

The launcher provides multiple ways to work with applications:

1. **Search and click**: Type in the search field to filter applications, then click on any app to launch it
2. **Pin applications**: Right-click on any app and select "Pin to top" to add it to your pinned apps section
3. **Unpin applications**: Right-click on a pinned app and select "Unpin" to remove it
4. **Direct command**: Type a command in the bottom field and press Enter or click "Launch"

## Features

- **All installed applications displayed** - Shows every application from your system
- **Real-time search** - Filter applications as you type
- **Pin favorite apps** - Right-click any app to pin it to the top for quick access
- **Persistent settings** - Your pinned apps and language preference are saved automatically
- **Minimalist interface** with clean design
- **Automatic application launch** via prime-run (uses NVIDIA GPU)
- **No console window** opens
- **Window automatically closes** after launching application
- **Window is centered** on screen
- **English/Russian language switcher** - Remembers your preference
- **Respects system theme**: Uses your system's cursor theme and font
- **Proper taskbar display**: Correctly shows as "Prime-Run Launcher" (not python3)
- **Scrollable app lists** - Browse through all your applications

## New Features in This Version

### Pinned Applications
- **Right-click to pin**: Right-click any application and select "Pin to top"
- **Dedicated pinned section**: Pinned apps appear at the top in their own section
- **Visual indicator**: Pinned apps show a 📌 emoji next to their name
- **Easy unpinning**: Right-click a pinned app and select "Unpin"
- **Persistent across sessions**: Your pinned apps are saved and restored

### Persistent Settings
- **Language preference saved**: Your chosen language (English/Russian) is remembered
- **Pinned apps saved**: Your pinned applications are preserved between sessions
- **Config file location**: `~/.config/prime-launcher/config.json`
- **Automatic saving**: Settings are saved immediately when you make changes

### Complete Application List with Search
- Displays ALL installed applications from your system
- Real-time search filtering - just start typing to find apps
- Search by application name or command
- Scrollable list to browse all apps
- Each app shows its icon and full name
- Pinned apps are excluded from the main list to avoid duplication

### System Theme Integration
- Uses your system's default font (no hardcoded fonts)
- Respects your cursor theme completely
- Follows your desktop environment's look and feel

## Configuration File

Settings are stored in `~/.config/prime-launcher/config.json`:

```json
{
  "language": "en",
  "pinned_apps": [
    {
      "name": "Steam",
      "icon": "steam",
      "exec": "steam"
    }
  ]
}
```

You can manually edit this file if needed, but the launcher will update it automatically.

## Troubleshooting

### Application still shows as "python3" in panel
1. Make sure you're using the updated script with `os.environ['RESOURCE_NAME'] = 'prime-launcher'`
2. Close and reopen the application
3. If using a .desktop file, ensure `StartupWMClass=prime-launcher` is set
4. Some window managers cache window classes - try logging out and back in

### Pinned apps not saving
1. Check that `~/.config/prime-launcher/` directory exists and is writable
2. Look for errors in the terminal when running the launcher
3. Verify the config file at `~/.config/prime-launcher/config.json`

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
StartupWMClass=prime-launcher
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

## Как использовать

Лаунчер предоставляет несколько способов работы с приложениями:

1. **Поиск и клик**: Введите текст в поле поиска для фильтрации приложений, затем нажмите на любое приложение для запуска
2. **Закрепление приложений**: Щелкните правой кнопкой мыши по любому приложению и выберите "Закрепить" чтобы добавить его в секцию закрепленных
3. **Открепление приложений**: Щелкните правой кнопкой мыши по закрепленному приложению и выберите "Открепить"
4. **Прямая команда**: Введите команду в нижнее поле и нажмите Enter или кнопку "Войти"/"Launch"

## Особенности

- **Все установленные приложения отображаются** - Показывает каждое приложение из вашей системы
- **Поиск в реальном времени** - Фильтрация приложений по мере ввода
- **Закрепление избранных приложений** - Щелкните правой кнопкой по любому приложению чтобы закрепить его вверху для быстрого доступа
- **Сохранение настроек** - Ваши закрепленные приложения и выбор языка сохраняются автоматически
- **Минималистичный интерфейс** с чистым дизайном
- **Автоматический запуск приложений** через prime-run (использует NVIDIA GPU)
- **Консоль не открывается**
- **Окно автоматически закрывается** после запуска приложения
- **Окно центрируется** на экране
- **Переключатель языка** английский/русский - Запоминает ваш выбор
- **Следует системной теме**: Использует курсор и шрифты вашей системы
- **Правильное отображение в панели**: Корректно показывается как "Prime-Run Launcher" (не python3)
- **Прокручиваемые списки приложений** - Просматривайте все ваши приложения

## Новые возможности в этой версии

### Закрепленные приложения
- **Правый клик для закрепления**: Щелкните правой кнопкой по любому приложению и выберите "Закрепить"
- **Отдельная секция закрепленных**: Закрепленные приложения появляются вверху в своей секции
- **Визуальный индикатор**: Закрепленные приложения показывают эмодзи 📌 рядом с именем
- **Легкое открепление**: Щелкните правой кнопкой по закрепленному приложению и выберите "Открепить"
- **Сохранение между сеансами**: Ваши закрепленные приложения сохраняются и восстанавливаются

### Сохранение настроек
- **Выбор языка сохраняется**: Ваш выбранный язык (английский/русский) запоминается
- **Закрепленные приложения сохраняются**: Ваши закрепленные приложения сохраняются между сеансами
- **Расположение файла конфигурации**: `~/.config/prime-launcher/config.json`
- **Автоматическое сохранение**: Настройки сохраняются сразу при внесении изменений

### Полный список приложений с поиском
- Отображает ВСЕ установленные приложения из вашей системы
- Фильтрация поиска в реальном времени - просто начните печатать для поиска приложений
- Поиск по имени приложения или команде
- Прокручиваемый список для просмотра всех приложений
- Каждое приложение показывает свою иконку и полное имя
- Закрепленные приложения исключены из основного списка чтобы избежать дублирования

### Интеграция с системной темой
- Использует системный шрифт по умолчанию (без жестко заданных шрифтов)
- Полностью следует вашей теме курсора
- Следует внешнему виду вашего окружения рабочего стола

## Файл конфигурации

Настройки хранятся в `~/.config/prime-launcher/config.json`:

```json
{
  "language": "ru",
  "pinned_apps": [
    {
      "name": "Steam",
      "icon": "steam",
      "exec": "steam"
    }
  ]
}
```

Вы можете вручную редактировать этот файл при необходимости, но лаунчер обновит его автоматически.

## Решение проблем

### Приложение все еще показывается как "python3" в панели
1. Убедитесь, что используете обновленный скрипт с `os.environ['RESOURCE_NAME'] = 'prime-launcher'`
2. Закройте и снова откройте приложение
3. Если используете .desktop файл, убедитесь что установлен `StartupWMClass=prime-launcher`
4. Некоторые оконные менеджеры кэшируют классы окон - попробуйте выйти из системы и войти снова

### Закрепленные приложения не сохраняются
1. Проверьте что директория `~/.config/prime-launcher/` существует и доступна для записи
2. Ищите ошибки в терминале при запуске лаунчера
3. Проверьте файл конфигурации в `~/.config/prime-launcher/config.json`
