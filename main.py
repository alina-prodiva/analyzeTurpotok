import sys
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.figure import Figure
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from PyQt6.QtWidgets import (
    QWidget, QHBoxLayout, QVBoxLayout, QLabel, QApplication, QTableWidget,
    QTableWidgetItem, QPushButton, QFileDialog, QTextBrowser)
from PyQt6.QtCore import Qt


class DataChartWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setGeometry(100, 70, 1400, 700)
        self.setWindowTitle('Анализ табличных данных с помощью круговых диаграмм')

        # Основной горизонтальный макет (слева — таблица, справа — диаграмма)
        self.layout = QHBoxLayout()
        self.setLayout(self.layout)

        # 1. Левая часть — таблица
        self.table_layout = QVBoxLayout()
        self.table_label = QLabel("Табличные данные")
        self.table_label.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        self.table_label.setStyleSheet("font-weight: bold; font-size: 14px;")
        self.table_layout.addWidget(self.table_label)

        self.table = QTableWidget()
        self.table_layout.addWidget(self.table)

        self.layout.addLayout(self.table_layout, 2)

        # 2. Середина — диаграмма
        self.chart_layout = QVBoxLayout()
        self.chart_label = QLabel("Круговая диаграмма")
        self.chart_label.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        self.chart_label.setStyleSheet("font-weight: bold; font-size: 14px;")
        self.chart_layout.addWidget(self.chart_label)

        # Создаём фигуру matplotlib и canvas
        self.figure = Figure(figsize=(6, 6), dpi=100)
        self.canvas = FigureCanvas(self.figure)
        self.chart_layout.addWidget(self.canvas, 2)

        self.layout.addLayout(self.chart_layout, 3)

        # 3. Правая часть настройки
        self.settings_layout = QVBoxLayout()
        self.settings_label = QLabel("Настройки")
        self.settings_label.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        self.settings_label.setStyleSheet("font-weight: bold; font-size: 14px;")
        self.settings_layout.addWidget(self.settings_label)

        self.button_select = QPushButton("Выберите файл")
        self.button_select.clicked.connect(self.on_button_select)
        self.settings_layout.addWidget(self.button_select)

        self.filePath = QTextBrowser()
        self.settings_layout.addWidget(self.filePath)

        self.button_draw = QPushButton("Построить диаграмму")
        self.button_draw.clicked.connect(self.on_button_draw)
        self.settings_layout.addWidget(self.button_draw)
        self.settings_layout.addSpacing(580)

        self.layout.addLayout(self.settings_layout)

    def on_button_select(self):
        self.file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Выберите файл",
            "",  # начальная директория (пустая = домашняя)
            "Табличные данные (*.xlsx *.xls *.csv);;Все файлы (*.*)"
        )
        if isinstance(self.file_path, str):
            self.filePath.setText(self.file_path)
            if self.file_path.endswith('.csv'):
                self.df = pd.read_csv(self.file_path)
                self.data = self.df.values.tolist()
            elif self.file_path.endswith(('.xlsx', '.xls')):
                self.df = pd.read_excel(self.file_path)
                self.data = self.df.values.tolist()
            else:
                raise ValueError("Поддерживаются только файлы CSV и Excel (.csv, .xlsx, .xls)")
        else:
            self.df = self.file_path.copy()

        if self.data:
            # Заполняем таблицу
            self.table.clear()
            self.table.setRowCount(self.df.shape[0])
            self.table.setColumnCount(self.df.shape[1])
            self.table.setHorizontalHeaderLabels([str(x) for x in list(self.df.columns.values)])

            for i, row in enumerate(self.data):
                for j, elem in enumerate(row):
                    self.table.setItem(i, j, QTableWidgetItem(str(elem)))

        self.update()

    def on_button_draw(self):
        titles = [str(x) for x in list(self.df.columns.values)[1:]]
        labels_col = [line[0] for line in self.data]
        values_col = [str(line[1]) for line in self.data]

        self.figure, ax = plt.subplots()
        ax.pie(
            values_col,
            labels=labels_col,
            autopct='%1.1f%%',
            textprops={'fontsize': 10}
        )

        self.figure.tight_layout()
        self.figure.show()
        self.update()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    win = DataChartWidget()
    win.show()
    sys.exit(app.exec())