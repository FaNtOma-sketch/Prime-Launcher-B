#!/usr/bin/env python3
"""
Minimal launcher for running applications via prime-run
"""

import sys
import os
import subprocess
import configparser
import json
from pathlib import Path
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout,
                             QLineEdit, QPushButton, QLabel, QScrollArea, 
                             QFrame, QGridLayout, QSizePolicy, QMenu)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QIcon, QCursor

class AppButton(QPushButton):
    """Кнопка приложения с иконкой и текстом"""
    pin_requested = pyqtSignal(dict)
    unpin_requested = pyqtSignal(dict)
    
    def __init__(self, app_info, is_pinned=False, parent=None):
        super().__init__(parent)
        self.app_info = app_info
        self.is_pinned = is_pinned
        
        # Установка иконки
        icon = QIcon.fromTheme(app_info['icon'], QIcon.fromTheme('application-x-executable'))
        self.setIcon(icon)
        self.setIconSize(self.sizeHint())
        
        # Установка текста
        self.setText(app_info['name'])
        
        # Стиль кнопки
        self.setFixedHeight(50)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.setFocusPolicy(Qt.NoFocus)
        
        # Выравнивание текста по левому краю с отступом для индикатора закрепления
        pin_indicator = "📌 " if self.is_pinned else ""
        self.setText(pin_indicator + app_info['name'])
        self.setStyleSheet("QPushButton { text-align: left; padding-left: 5px; }")
        
        # Контекстное меню
        self.setContextMenuPolicy(Qt.CustomContextMenu)
        self.customContextMenuRequested.connect(self.show_context_menu)
    
    def show_context_menu(self, position):
        """Показать контекстное меню для закрепления/открепления"""
        menu = QMenu(self)
        
        if self.is_pinned:
            unpin_action = menu.addAction("Unpin" if not hasattr(self.parent(), 'is_russian') or not self.parent().is_russian else "Открепить")
            action = menu.exec_(self.mapToGlobal(position))
            if action == unpin_action:
                self.unpin_requested.emit(self.app_info)
        else:
            pin_action = menu.addAction("Pin to top" if not hasattr(self.parent(), 'is_russian') or not self.parent().is_russian else "Закрепить")
            action = menu.exec_(self.mapToGlobal(position))
            if action == pin_action:
                self.pin_requested.emit(self.app_info)

class PrimeLauncher(QWidget):
    def __init__(self):
        super().__init__()
        self.config_file = Path.home() / '.config' / 'prime-launcher' / 'config.json'
        self.load_config()
        
        self.texts = {
            'en': {
                'title': 'Prime-Run Launcher',
                'search_label': 'Search applications:',
                'search_placeholder': 'Type to search...',
                'pinned_label': 'Pinned Applications:',
                'all_apps_label': 'All Applications:',
                'or_label': 'Or enter command:',
                'cmd_placeholder': 'e.g.: steam',
                'button': 'Launch',
                'lang_button': 'RU'
            },
            'ru': {
                'title': 'Prime-Run Лаунчер',
                'search_label': 'Поиск приложений:',
                'search_placeholder': 'Введите для поиска...',
                'pinned_label': 'Закрепленные приложения:',
                'all_apps_label': 'Все приложения:',
                'or_label': 'Или введите команду:',
                'cmd_placeholder': 'например: steam',
                'button': 'Войти',
                'lang_button': 'EN'
            }
        }
        self.all_apps = self.get_installed_apps()
        self.filtered_apps = self.all_apps.copy()
        self.init_ui()
        
    def load_config(self):
        """Загрузка конфигурации из файла"""
        self.is_russian = False
        self.pinned_apps = []
        
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r') as f:
                    config = json.load(f)
                    self.is_russian = config.get('language', 'en') == 'ru'
                    self.pinned_apps = config.get('pinned_apps', [])
            except Exception as e:
                print(f"Error loading config: {e}")
    
    def save_config(self):
        """Сохранение конфигурации в файл"""
        self.config_file.parent.mkdir(parents=True, exist_ok=True)
        
        config = {
            'language': 'ru' if self.is_russian else 'en',
            'pinned_apps': self.pinned_apps
        }
        
        try:
            with open(self.config_file, 'w') as f:
                json.dump(config, f, indent=2)
        except Exception as e:
            print(f"Error saving config: {e}")
        
    def get_text(self, key):
        lang = 'ru' if self.is_russian else 'en'
        return self.texts[lang][key]
    
    def get_installed_apps(self):
        """Получение списка всех установленных приложений из .desktop файлов"""
        apps = []
        desktop_paths = [
            Path.home() / '.local/share/applications',
            Path('/usr/share/applications'),
            Path('/usr/local/share/applications'),
            Path('/var/lib/flatpak/exports/share/applications'),
            Path.home() / '.local/share/flatpak/exports/share/applications'
        ]
        
        seen_names = set()
        
        for desktop_path in desktop_paths:
            if not desktop_path.exists():
                continue
                
            for desktop_file in desktop_path.glob('*.desktop'):
                try:
                    config = configparser.ConfigParser(interpolation=None)
                    config.read(desktop_file, encoding='utf-8')
                    
                    if 'Desktop Entry' not in config:
                        continue
                    
                    entry = config['Desktop Entry']
                    
                    # Пропускаем скрытые приложения
                    if entry.get('NoDisplay', 'false').lower() == 'true':
                        continue
                    
                    # Пропускаем приложения только для конкретных DE
                    only_show_in = entry.get('OnlyShowIn', '')
                    if only_show_in:
                        continue
                    
                    name = entry.get('Name', '')
                    icon = entry.get('Icon', '')
                    exec_cmd = entry.get('Exec', '')
                    
                    if not name or not exec_cmd:
                        continue
                    
                    # Определяем тип приложения (Flatpak или обычное)
                    is_flatpak = False
                    exec_base = exec_cmd
                    
                    # Проверяем, является ли это Flatpak приложением
                    if '/flatpak' in str(desktop_file) or 'flatpak run' in exec_cmd.lower():
                        is_flatpak = True
                        # Извлекаем Flatpak app ID из имени файла или команды
                        if 'flatpak run' in exec_cmd:
                            # Парсим команду типа: flatpak run --branch=stable --arch=x86_64 com.valvesoftware.Steam
                            parts = exec_cmd.split()
                            for i, part in enumerate(parts):
                                if part == 'run' and i + 1 < len(parts):
                                    # Следующий аргумент после 'run' - это app ID (или флаг)
                                    for j in range(i + 1, len(parts)):
                                        if not parts[j].startswith('-'):
                                            exec_base = parts[j]
                                            break
                                    break
                        else:
                            # Извлекаем app ID из имени файла (например: com.valvesoftware.Steam.desktop)
                            app_id = desktop_file.stem
                            exec_base = app_id
                    else:
                        # Обычное приложение - извлекаем команду без аргументов
                        exec_base = exec_cmd.split()[0] if exec_cmd else ''
                        # Убираем спецсимволы
                        for symbol in ['%u', '%U', '%f', '%F', '%c', '%k', '%i']:
                            exec_base = exec_base.replace(symbol, '')
                        exec_base = exec_base.strip()
                    
                    # Избегаем дубликатов по имени
                    if name.lower() in seen_names:
                        continue
                    
                    seen_names.add(name.lower())
                    apps.append({
                        'name': name,
                        'icon': icon,
                        'exec': exec_base,
                        'is_flatpak': is_flatpak
                    })
                    
                except Exception:
                    continue
        
        # Сортируем по имени
        apps.sort(key=lambda x: x['name'].lower())
        return apps
    
    def is_app_pinned(self, app):
        """Проверка, закреплено ли приложение"""
        return any(p['exec'] == app['exec'] for p in self.pinned_apps)
    
    def pin_app(self, app):
        """Закрепить приложение"""
        if not self.is_app_pinned(app):
            self.pinned_apps.append(app)
            self.save_config()
            self.refresh_app_lists()
    
    def unpin_app(self, app):
        """Открепить приложение"""
        self.pinned_apps = [p for p in self.pinned_apps if p['exec'] != app['exec']]
        self.save_config()
        self.refresh_app_lists()
        
    def init_ui(self):
        # Настройка окна
        self.setWindowTitle(self.get_text('title'))
        self.setWindowIcon(QIcon.fromTheme('nvidia-settings'))
        
        # Создание основного layout
        main_layout = QVBoxLayout()
        main_layout.setSpacing(10)
        main_layout.setContentsMargins(20, 20, 20, 20)
        
        # Верхняя панель с кнопкой языка
        top_layout = QHBoxLayout()
        top_layout.addStretch()
        
        # Кнопка переключения языка
        self.lang_button = QPushButton(self.get_text('lang_button'))
        self.lang_button.setFixedSize(35, 25)
        self.lang_button.clicked.connect(self.toggle_language)
        self.lang_button.setFocusPolicy(Qt.NoFocus)
        top_layout.addWidget(self.lang_button)
        
        main_layout.addLayout(top_layout)
        
        # Метка поиска
        self.search_label = QLabel(self.get_text('search_label'))
        main_layout.addWidget(self.search_label)
        
        # Поле поиска
        self.search_field = QLineEdit()
        self.search_field.setPlaceholderText(self.get_text('search_placeholder'))
        self.search_field.textChanged.connect(self.filter_apps)
        main_layout.addWidget(self.search_field)
        
        # Секция закрепленных приложений
        self.pinned_label = QLabel(self.get_text('pinned_label'))
        main_layout.addWidget(self.pinned_label)
        
        self.pinned_scroll = QScrollArea()
        self.pinned_scroll.setWidgetResizable(True)
        self.pinned_scroll.setFrameShape(QFrame.StyledPanel)
        self.pinned_scroll.setMaximumHeight(200)
        
        self.pinned_container = QWidget()
        self.pinned_layout = QVBoxLayout(self.pinned_container)
        self.pinned_layout.setSpacing(2)
        self.pinned_layout.setContentsMargins(5, 5, 5, 5)
        
        self.pinned_scroll.setWidget(self.pinned_container)
        main_layout.addWidget(self.pinned_scroll)
        
        # Скрываем секцию закрепленных, если нет закрепленных приложений
        if not self.pinned_apps:
            self.pinned_label.hide()
            self.pinned_scroll.hide()
        
        # Метка для всех приложений
        self.all_apps_label = QLabel(self.get_text('all_apps_label'))
        main_layout.addWidget(self.all_apps_label)
        
        # Область прокрутки для всех приложений
        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setFrameShape(QFrame.StyledPanel)
        self.scroll.setMinimumHeight(200)
        self.scroll.setMaximumHeight(300)
        
        # Контейнер для приложений
        self.apps_container = QWidget()
        self.apps_layout = QVBoxLayout(self.apps_container)
        self.apps_layout.setSpacing(2)
        self.apps_layout.setContentsMargins(5, 5, 5, 5)
        
        self.scroll.setWidget(self.apps_container)
        main_layout.addWidget(self.scroll)
        
        # Разделитель
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setFrameShadow(QFrame.Sunken)
        main_layout.addWidget(line)
        
        # Метка для ручного ввода
        self.or_label = QLabel(self.get_text('or_label'))
        main_layout.addWidget(self.or_label)
        
        # Поле ввода команды
        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText(self.get_text('cmd_placeholder'))
        self.input_field.returnPressed.connect(self.launch_app_from_input)
        main_layout.addWidget(self.input_field)
        
        # Кнопка запуска
        self.launch_button = QPushButton(self.get_text('button'))
        self.launch_button.clicked.connect(self.launch_app_from_input)
        self.launch_button.setDefault(True)
        main_layout.addWidget(self.launch_button)
        
        self.setLayout(main_layout)
        
        # Populate apps lists
        self.populate_pinned_apps()
        self.populate_apps()
        
        # Устанавливаем размер окна
        self.setFixedWidth(500)
        self.adjustSize()
        
        # Центрирование окна
        screen = QApplication.primaryScreen().geometry()
        x = (screen.width() - self.width()) // 2
        y = (screen.height() - self.height()) // 2
        self.move(x, y)
        
        # Фокус на поле поиска
        self.search_field.setFocus()
    
    def populate_pinned_apps(self):
        """Заполнение списка закрепленных приложений"""
        # Очистка предыдущих виджетов
        while self.pinned_layout.count():
            item = self.pinned_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
        
        # Добавление закрепленных приложений
        for app in self.pinned_apps:
            # Проверяем, что приложение все еще существует
            if not any(a['exec'] == app['exec'] for a in self.all_apps):
                continue
                
            app_btn = AppButton(app, is_pinned=True)
            is_flatpak = app.get('is_flatpak', False)
            app_btn.clicked.connect(lambda checked, exec_cmd=app['exec'], fp=is_flatpak: self.launch_app_direct(exec_cmd, fp))
            app_btn.unpin_requested.connect(self.unpin_app)
            self.pinned_layout.addWidget(app_btn)
        
        # Добавляем растягивающийся элемент в конец
        self.pinned_layout.addStretch()
        
        # Показываем/скрываем секцию в зависимости от наличия закрепленных
        has_pinned = any(any(a['exec'] == p['exec'] for a in self.all_apps) for p in self.pinned_apps)
        self.pinned_label.setVisible(has_pinned)
        self.pinned_scroll.setVisible(has_pinned)
        
    def populate_apps(self):
        """Заполнение списка приложений"""
        # Очистка предыдущих виджетов
        while self.apps_layout.count():
            item = self.apps_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
        
        # Добавление отфильтрованных приложений (кроме закрепленных)
        for app in self.filtered_apps:
            if self.is_app_pinned(app):
                continue
                
            app_btn = AppButton(app, is_pinned=False)
            is_flatpak = app.get('is_flatpak', False)
            app_btn.clicked.connect(lambda checked, exec_cmd=app['exec'], fp=is_flatpak: self.launch_app_direct(exec_cmd, fp))
            app_btn.pin_requested.connect(self.pin_app)
            self.apps_layout.addWidget(app_btn)
        
        # Добавляем растягивающийся элемент в конец
        self.apps_layout.addStretch()
    
    def refresh_app_lists(self):
        """Обновление обоих списков приложений"""
        self.populate_pinned_apps()
        self.populate_apps()
        
    def filter_apps(self, text):
        """Фильтрация приложений по поисковому запросу"""
        search_text = text.lower().strip()
        
        if not search_text:
            self.filtered_apps = self.all_apps.copy()
        else:
            self.filtered_apps = [
                app for app in self.all_apps 
                if search_text in app['name'].lower() or search_text in app['exec'].lower()
            ]
        
        self.populate_apps()
        
    def toggle_language(self):
        self.is_russian = not self.is_russian
        self.save_config()
        self.update_texts()
        
    def update_texts(self):
        self.setWindowTitle(self.get_text('title'))
        self.search_label.setText(self.get_text('search_label'))
        self.search_field.setPlaceholderText(self.get_text('search_placeholder'))
        self.pinned_label.setText(self.get_text('pinned_label'))
        self.all_apps_label.setText(self.get_text('all_apps_label'))
        self.or_label.setText(self.get_text('or_label'))
        self.input_field.setPlaceholderText(self.get_text('cmd_placeholder'))
        self.launch_button.setText(self.get_text('button'))
        self.lang_button.setText(self.get_text('lang_button'))
        
    def launch_app_from_input(self):
        app_name = self.input_field.text().strip()
        if app_name:
            self.launch_app_direct(app_name)
    
    def launch_app_direct(self, exec_cmd, is_flatpak=False):
        """Запуск приложения через prime-run"""
        try:
            if is_flatpak:
                # Для Flatpak приложений используем: prime-run flatpak run <app-id>
                subprocess.Popen(
                    ['prime-run', 'flatpak', 'run', exec_cmd],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                    start_new_session=True
                )
            else:
                # Для обычных приложений
                subprocess.Popen(
                    ['prime-run', exec_cmd],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                    start_new_session=True
                )
            self.close()
        except Exception as e:
            print(f"Error launching: {e}")

def main():
    # Установка переменных окружения ДО создания QApplication
    os.environ['RESOURCE_NAME'] = 'prime-launcher'
    
    app = QApplication(sys.argv)
    
    # Устанавливаем имя приложения
    app.setApplicationName("prime-launcher")
    app.setDesktopFileName("prime-launcher")
    
    # Минималистичный стиль
    app.setStyle('Fusion')
    
    launcher = PrimeLauncher()
    launcher.show()
    
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()
