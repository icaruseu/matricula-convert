import os
import sys

from PySide6.QtGui import QPalette
from PySide6.QtWidgets import (
    QLabel,
    QLineEdit,
    QProgressBar,
    QPushButton,
    QWidget,
)

from modules.logger import Logger

log = Logger()


def get_root_dir() -> str:
    main_file: str | None = getattr(sys.modules["__main__"], "__file__", None)
    if main_file is None:
        log.error("Executable directory not found.")
        sys.exit(1)
    return os.path.dirname(os.path.abspath(main_file))


class UIHelper:
    def __init__(self, parent: QWidget):
        self.parent = parent
        self.button_width = 150
        self.color_mod = 105
        self.color_mod_hover = 115
        self.ele_height = 25
        self.spacing = 10
        self.radius = 5

        palette = self.parent.palette()
        self.rounded_style = f"border-radius: {self.radius}px;"
        self.section_bg_color = (
            palette.color(QPalette.ColorRole.Window).lighter(self.color_mod).name()
        )
        self.input_bg_color = (
            palette.color(QPalette.ColorRole.Base).darker(self.color_mod).name()
        )
        self.bold_font_style = "font-weight: bold;"
        self.step_label_style = f"{self.bold_font_style} font-size: 14px;"

        self.input_style = f"""
            background-color: {self.input_bg_color};
            padding: 0 {self.spacing}px;
            {self.rounded_style}
            border: none;
            line-height: {self.ele_height}px;
        """

        highlight = palette.color(QPalette.ColorRole.Highlight)
        highlighted_text = palette.color(QPalette.ColorRole.HighlightedText)
        self.button_style = f"""
            QPushButton {{
                background-color: {highlight.name()};
                color: {highlighted_text.name()};
                padding: 5px 10px;
                {self.rounded_style}
                border: none;
            }}
            QPushButton:hover {{
                background-color: {highlight.lighter(self.color_mod_hover).name()};
            }}
        """

        self.title_style = f"{self.bold_font_style} font-size: 18px;"

        self.progress_bar_style = f"""
            QProgressBar {{
                {self.rounded_style}
                background-color: {self.input_bg_color};
                color: {self.input_bg_color};
                text-align: left;
                border: none;
            }}
            QProgressBar::chunk {{
                background-color: {highlight.name()};
                {self.rounded_style}
            }}
        """

        self.intro_widget_style = (
            f"background-color: {self.section_bg_color}; {self.rounded_style}"
        )
        self.step_widget_style = (
            f"background-color: {self.section_bg_color}; {self.rounded_style}"
        )

    def get_main_dir(self) -> str:
        if getattr(sys, "frozen", False):
            return os.path.dirname(sys.executable)
        return get_root_dir()

    def get_resource_path(self, name: str) -> str:
        bundle_dir: str | None = getattr(sys, "_MEIPASS", None)
        icon_dir = bundle_dir if bundle_dir else self.get_main_dir()
        return os.path.join(icon_dir, "resources", name)

    def create_button(self, text: str) -> QPushButton:
        button = QPushButton(text, self.parent)
        button.setStyleSheet(self.button_style)
        button.setFixedHeight(self.ele_height)
        button.setFixedWidth(self.button_width)
        return button

    def create_input(self) -> QLineEdit:
        input_field = QLineEdit(self.parent)
        input_field.setStyleSheet(self.input_style)
        input_field.setFixedHeight(self.ele_height)
        return input_field

    def create_progress_bar(self) -> QProgressBar:
        progress_bar = QProgressBar(self.parent)
        progress_bar.setStyleSheet(self.progress_bar_style)
        progress_bar.setFixedHeight(self.ele_height)
        progress_bar.setFormat(" %p%")
        return progress_bar

    def create_title_label(self, text: str) -> QLabel:
        label = QLabel(text, self.parent)
        label.setStyleSheet(self.title_style)
        return label

    def create_step_label(self, text: str) -> QLabel:
        label = QLabel(text, self.parent)
        label.setStyleSheet(self.step_label_style)
        return label

    def create_description(self, text: str) -> QLabel:
        label = QLabel(text)
        label.setWordWrap(True)
        return label
