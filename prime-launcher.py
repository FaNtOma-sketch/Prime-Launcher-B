#!/usr/bin/env python3
"""
Minimal launcher for running applications via prime-run
"""

import sys
import subprocess
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout,
                             QLineEdit, QPushButton, QLabel)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QIcon

class PrimeLauncher(QWidget):
    def __init__(self):
        super().__init__()
        self.is_russian = False
        self.texts = {
            'en': {
                'title': 'Prime-Run Launcher',
                'label': 'Enter application name:',
                'placeholder': 'e.g.: steam',
                'button': 'Launch',
                'lang_button': 'RU'
            },
            'ru': {
                'title': 'Prime-Run Лаунчер',
                'label': 'Введите название приложения:',
                'placeholder': 'например: steam',
                'button': 'Войти',
                'lang_button': 'EN'
            }
        }
        self.init_ui()
        
    def get_text(self, key):
        lang = 'ru' if self.is_russian else 'en'
        return self.texts[lang][key]
        
    def init_ui(self):
        # Настройка окна
        self.setWindowTitle(self.get_text('title'))
        self.setFixedSize(400, 150)
        
        # Установка имени класса окна для корректного отображения в панели задач
        self.setWindowIcon(QIcon.fromTheme('nvidia-settings'))
        
        # Центрирование окна
        screen = QApplication.primaryScreen().geometry()
        x = (screen.width() - self.width()) // 2
        y = (screen.height() - self.height()) // 2
        self.move(x, y)
        
        # Создание основного layout
        main_layout = QVBoxLayout()
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(30, 30, 30, 30)
        
        # Верхняя панель с меткой и кнопкой языка
        top_layout = QHBoxLayout()
        
        # Метка
        self.label = QLabel(self.get_text('label'))
        self.label.setFont(QFont('Sans', 10))
        top_layout.addWidget(self.label)
        
        top_layout.addStretch()
        
        # Кнопка переключения языка
        self.lang_button = QPushButton(self.get_text('lang_button'))
        self.lang_button.setFont(QFont('Sans', 8))
        self.lang_button.setFixedSize(35, 25)
        self.lang_button.clicked.connect(self.toggle_language)
        # Убираем обводку фокуса с кнопки языка
        self.lang_button.setFocusPolicy(Qt.NoFocus)
        top_layout.addWidget(self.lang_button)
        
        main_layout.addLayout(top_layout)
        
        # Поле ввода
        self.input_field = QLineEdit()
        self.input_field.setFont(QFont('Sans', 11))
        self.input_field.setPlaceholderText(self.get_text('placeholder'))
        self.input_field.returnPressed.connect(self.launch_app)
        # Убираем пользовательский курсор, чтобы использовался системный
        self.input_field.setCursor(Qt.IBeamCursor)
        main_layout.addWidget(self.input_field)
        
        # Кнопка запуска
        self.launch_button = QPushButton(self.get_text('button'))
        self.launch_button.setFont(QFont('Sans', 10))
        self.launch_button.clicked.connect(self.launch_app)
        self.launch_button.setDefault(True)
        main_layout.addWidget(self.launch_button)
        
        self.setLayout(main_layout)
        
        # Фокус на поле ввода
        self.input_field.setFocus()
        
    def toggle_language(self):
        self.is_russian = not self.is_russian
        self.update_texts()
        
    def update_texts(self):
        self.setWindowTitle(self.get_text('title'))
        self.label.setText(self.get_text('label'))
        self.input_field.setPlaceholderText(self.get_text('placeholder'))
        self.launch_button.setText(self.get_text('button'))
        self.lang_button.setText(self.get_text('lang_button'))
        
    def launch_app(self):
        app_name = self.input_field.text().strip()
        
        if not app_name:
            return
            
        try:
            # Запуск приложения через prime-run без открытия консоли
            subprocess.Popen(
                ['prime-run', app_name],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                start_new_session=True
            )
            # Закрытие лаунчера после запуска
            self.close()
        except Exception as e:
            print(f"Error launching: {e}")

def main():
    app = QApplication(sys.argv)
    
    # Устанавливаем имя приложения для корректного отображения в панели задач
    app.setApplicationName("Prime-Run Launcher")
    app.setApplicationDisplayName("Prime-Run Launcher")
    app.setDesktopFileName("prime-launcher")
    
    # Минималистичный стиль
    app.setStyle('Fusion')
    
    launcher = PrimeLauncher()
    launcher.show()
    
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()
