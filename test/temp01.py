import sys
from PyQt5.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QTreeView,
    QListView,
    QTextEdit,
    QPushButton,
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QStandardItemModel, QStandardItem


class Model:
    def __init__(self):
        self.data = []

    def add_item(self, item):
        self.data.append(item)


class Controller:
    def __init__(self, model, view):
        self.model = model
        self.view = view
        self.view.set_controller(self)

    def add_item(self, item):
        self.model.add_item(item)
        self.view.update_list()
        self.view.update_tree()


class View(QMainWindow):
    def __init__(self):
        super().__init__()

        self.model = QStandardItemModel()
        self.model.setHorizontalHeaderLabels(["Data"])
        self.controller = None

        self.list_view = QListView(self)
        self.list_view.setModel(self.model)

        self.tree_view = QTreeView(self)
        self.tree_view.setModel(self.model)

        self.text_edit = QTextEdit(self)

        self.add_button = QPushButton("Add Item", self)
        self.add_button.clicked.connect(self.add_item)

        central_widget = QWidget(self)
        layout = QVBoxLayout(central_widget)
        layout.addWidget(self.list_view)
        layout.addWidget(self.tree_view)
        layout.addWidget(self.text_edit)
        layout.addWidget(self.add_button)

        self.setCentralWidget(central_widget)

    def set_controller(self, controller):
        self.controller = controller

    def update_list(self):
        self.model.clear()
        for item in self.controller.model.data:
            self.model.appendRow(QStandardItem(item))

    def update_tree(self):
        self.tree_view.expandAll()

    def add_item(self):
        item = "New Item"
        self.controller.add_item(item)


def main():
    app = QApplication(sys.argv)
    view = View()
    model = Model()
    Controller(model, view)

    view.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
