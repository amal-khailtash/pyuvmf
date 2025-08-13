import sys

from qtpy.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QVBoxLayout, QWidget, QPushButton, QLineEdit


class Model:
    def __init__(self):
        self.root = QTreeWidgetItem()
        self.root.setText(0, "Root")
        self.tree = QTreeWidget()
        self.tree.setHeaderLabels(["Name"])

    def add_child(self, parent, name):
        child = QTreeWidgetItem(parent)
        child.setText(0, name)

    def remove_item(self, item):
        parent = item.parent()
        if parent:
            parent.removeChild(item)
        else:
            self.tree.invisibleRootItem().removeChild(item)


class Controller:
    def __init__(self, model, view):
        self.model = model
        self.view = view
        self.view.set_controller(self)
        self.view.tree.addTopLevelItem(self.model.root)

    def add_item(self):
        text = self.view.name_input.text()
        selected_item = self.view.tree.currentItem()
        if text and selected_item:
            self.model.add_child(selected_item, text)
            self.view.name_input.clear()
        elif text:
            self.model.add_child(self.model.root, text)
            self.view.name_input.clear()

    def remove_item(self):
        selected_item = self.view.tree.currentItem()
        if selected_item:
            self.model.remove_item(selected_item)


class View(QWidget):
    def __init__(self):
        super().__init__()

        self.controller = None

        self.name_input = QLineEdit()
        self.add_button = QPushButton("Add Item")
        self.remove_button = QPushButton("Remove Item")
        self.tree = QTreeWidget()

        layout = QVBoxLayout()
        layout.addWidget(self.name_input)
        layout.addWidget(self.add_button)
        layout.addWidget(self.remove_button)
        layout.addWidget(self.tree)
        self.setLayout(layout)

    def set_controller(self, controller):
        self.controller = controller
        self.add_button.clicked.connect(self.controller.add_item)
        self.remove_button.clicked.connect(self.controller.remove_item)


def main():
    app = QApplication(sys.argv)
    main_window = QMainWindow()
    main_window.setWindowTitle("Dynamic QTreeWidget Example")

    model = Model()
    view = View()
    controller = Controller(model, view)

    main_window.setCentralWidget(view)
    main_window.show()

    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
