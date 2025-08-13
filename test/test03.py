import sys

from qtpy.QtCore import Qt
from qtpy.QtGui import QIcon
from qtpy.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QHBoxLayout, QVBoxLayout, QWidget, QPushButton, QLineEdit, QComboBox, QHeaderView


class Model:
    def __init__(self):
        self.root = QTreeWidgetItem()
        self.root.setText(0, "Root")
        self.root.setIcon(0, QIcon.fromTheme("folder"))
        self.root.setText(1, "0")  # Initial age value
        self.tree = QTreeWidget()
        self.tree.setHeaderLabels(["Name", "Age"])
        self.tree.header().setSectionResizeMode(QHeaderView.Stretch)

    def add_child(self, parent, name, age):
        child = QTreeWidgetItem(parent)
        child.setText(0, name)
        child.setIcon(0, QIcon.fromTheme("text-x-generic"))
        child.setText(1, str(age))
        child.setFlags(child.flags() | Qt.ItemIsEditable)  # Enable editing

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
        self.view.tree.itemDoubleClicked.connect(self.edit_item)

    def add_item(self):
        name = self.view.name_input.text()
        age = int(self.view.age_input.text())
        selected_item = self.view.tree.currentItem()
        if name and selected_item:
            self.model.add_child(selected_item, name, age)
            self.view.name_input.clear()
            self.view.age_input.clear()
        elif name:
            self.model.add_child(self.model.root, name, age)
            self.view.name_input.clear()
            self.view.age_input.clear()

    def remove_item(self):
        selected_item = self.view.tree.currentItem()
        if selected_item:
            self.model.remove_item(selected_item)

    def edit_item(self, item, column):
        if column == 0:  # Allow editing only in the "Name" column
            self.view.tree.editItem(item, column)


class View(QWidget):
    def __init__(self):
        super().__init__()

        self.controller = None

        self.name_input = QLineEdit()
        self.age_input = QLineEdit()
        self.add_button = QPushButton(QIcon.fromTheme("list-add"), "")  # add
        self.remove_button = QPushButton(QIcon.fromTheme("list-remove"), "")  # edit-delete
        self.tree = QTreeWidget()
        self.tree.setColumnCount(2)

        layout = QVBoxLayout()
        layout.addWidget(self.name_input)
        layout.addWidget(self.age_input)

        # layout.addWidget(self.add_button)
        # layout.addWidget(self.remove_button)
        # layout.addWidget(self.tree)

        button_layout = QHBoxLayout()
        button_layout.addWidget(self.add_button)
        button_layout.addWidget(self.remove_button)
        layout.addLayout(button_layout)
        layout.addWidget(self.tree)

        self.setLayout(layout)

        self.set_alternate_row_colors()

    def set_controller(self, controller):
        self.controller = controller
        self.add_button.clicked.connect(self.controller.add_item)
        self.remove_button.clicked.connect(self.controller.remove_item)

    def set_alternate_row_colors(self):
        self.tree.setAlternatingRowColors(True)
        # self.tree.setStyleSheet(
        #     "QTreeWidget::item:nth-child(odd) { background-color: #f0f0f0; }"
        # )


def main():
    app = QApplication(sys.argv)


    if QIcon.themeName() == "":
        print("Empty!")
    else:
        print(QIcon.themeName())

    # QIcon.setThemeName("Adwaita")
    # QIcon.setThemeName("Bluecurve")
    # QIcon.setThemeName("default")
    QIcon.setThemeName("gnome")
    # QIcon.setThemeName("oxygen")

    main_window = QMainWindow()
    main_window.setWindowTitle("Dynamic QTreeWidget Example with Multiple Columns")

    model = Model()
    view = View()
    controller = Controller(model, view)

    main_window.setCentralWidget(view)
    main_window.show()

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
