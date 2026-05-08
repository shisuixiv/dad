import sys
from PyQt6.QtWidgets import QApplication, QWidget, QLineEdit, QPushButton, QListWidget, QVBoxLayout, QLabel

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("To-Do List by Ali")
        self.resize(400,300)
        self.init_ui()
        
    def init_ui(self):

        self.label = QLabel("Статус: ")
        self.input_l = QLineEdit("")
        self.input_l.setPlaceholderText("Введите новую задачу...")
    
        btn = self.btn = QPushButton("Добавить задачу")
        btn.clicked.connect(self.add_task)

        self.list_widget = QListWidget()

        btn2 = self.btn2 = QPushButton("Удалить выбранное")
        btn2.clicked.connect(self.delete_task)
        layout = QVBoxLayout() 

        layout.addWidget(self.label)
        layout.addWidget(self.input_l)
        layout.addWidget(btn)
        layout.addWidget(self.list_widget)
        layout.addWidget(btn2)
        self.setLayout(layout)
    def add_task(self):
        task = self.input_l.text()
        if not task :
            self.label.setText("Статус: Ошибка!")   
        else:
            self.list_widget.addItem(task)
            self.label.setText("Статус: Добавлено!")
    def delete_task(self):
        task = self.list_widget.currentRow()
        self.list_widget.takeItem(task)
        self.label.setText("Статус: Удалено!")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = MainWindow()
    w.show()
    sys.exit(app.exec())