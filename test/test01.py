import sys

from dataclasses import dataclass

from qtpy.QtCore import Qt, QAbstractTableModel, QVariant
from qtpy.QtWidgets import QApplication, QMainWindow, QWidget, QTableView, QVBoxLayout
from qtpy.QtWidgets import QLabel, QLineEdit, QPushButton, QDialog, QDialogButtonBox, QMessageBox
from qtpy.QtWidgets import QTreeWidget, QTreeWidgetItem
from qtpy import uic


@dataclass
class Nc:
    cst: str
    pNbr : str
    desc : str


# Define a data class as the model
@dataclass
class Person:
    name: str = ""
    age: int = 0


# class PersonModel(QAbstractTableModel):
#     def __init__(self, data):
#         super().__init__()
#         self._data = data
#
#     def data(self, index, role):
#         if role == Qt.DisplayRole:
#             person = self._data[index.row()]
#             return person.name if index.column() == 0 else person.age
#
#     def rowCount(self, index):
#         return len(self._data)
#
#     def columnCount(self, index):
#         return 2


# class NcTableModel(QAbstractTableModel):
#
#     def __init__(self, data, parent=None):
#         super().__init__(parent)
#         self._data = data
#
#     def rowCount(self, parent):
#         return len(self._data)
#
#     def columnCount(self, parent):
#         return len(Nc.__dataclass_fields__.keys())
#
#     def data(self, index, role=Qt.DisplayRole):
#         if not index.isValid():
#             return QVariant()
#         elif role == Qt.EditRole:
#             print( "edit mode" )
#             return None
#         elif role != Qt.DisplayRole:
#             return None
#         return tuple(self._data[index.row()])[index.column()]


# class Controller:
#     def __init__(self, model, view):
#         self.model = model
#         self.view = view
#         self.view.bind(self)
#
#     def update_model(self, name, age):
#         self.model.name = name
#         self.model.age = age
#         print(name, age)
#
#     def update_view(self):
#         self.view.name_input.setText(self.model.name)
#         self.view.age_input.setText(str(self.model.age))


class Model:
    def __init__(self):
        self.people = []

    def add_person(self, person):
        self.people.append(person)

    def remove_person(self, person):
        self.people.remove(person)

    def update_person(self, old_person, new_person):
        index = self.people.index(old_person)
        self.people[index] = new_person


class EditDialog(QDialog):
    def __init__(self, parent, name, age):
        super().__init__(parent)
        self.setWindowTitle("Edit Person")
        self.name_label = QLabel("Name:")
        self.name_input = QLineEdit()
        self.name_input.setText(name)
        self.age_label = QLabel("Age:")
        self.age_input = QLineEdit()
        self.age_input.setText(str(age))
        self.button_box = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        self.button_box.accepted.connect(self.accept)
        self.button_box.rejected.connect(self.reject)

        layout = QVBoxLayout()
        layout.addWidget(self.name_label)
        layout.addWidget(self.name_input)
        layout.addWidget(self.age_label)
        layout.addWidget(self.age_input)
        layout.addWidget(self.button_box)
        self.setLayout(layout)


class Controller:
    def __init__(self, model, view):
        self.model = model
        self.view = view
        self.view.set_controller(self)

    def add_person(self):
        name = self.view.name_input.text()
        age = int(self.view.age_input.text())
        person = Person(name, age)
        self.model.add_person(person)
        self.view.clear_input()
        self.view.update_tree()

    def edit_person(self):
        selected_item = self.view.tree_widget.currentItem()
        if selected_item:
            old_name = selected_item.text(0)
            old_age = int(selected_item.text(1))
            dialog = EditDialog(self.view, old_name, old_age)
            if dialog.exec_() == QDialog.Accepted:
                new_name = dialog.name_input.text()
                new_age = int(dialog.age_input.text())
                new_person = Person(new_name, new_age)
                old_person = Person(old_name, old_age)
                self.model.update_person(old_person, new_person)
                self.view.update_tree()
        else:
            self.show_message("Select a person to edit.")

    def delete_person(self):
        selected_item = self.view.tree_widget.currentItem()
        if selected_item:
            name = selected_item.text(0)
            age = int(selected_item.text(1))
            person = Person(name, age)
            self.model.remove_person(person)
            self.view.update_tree()
        else:
            self.show_message("Select a person to delete.")

    def add_child(self):
        selected_item = self.view.tree_widget.currentItem()
        if selected_item:
            name = self.view.name_input.text()
            age = int(self.view.age_input.text())
            person = Person(name, age)
            child_item = QTreeWidgetItem(selected_item)
            child_item.setText(0, person.name)
            child_item.setText(1, str(person.age))
            selected_item.addChild(child_item)
            self.view.clear_input()
        else:
            self.show_message("Select a person to add a child to.")

    def show_message(self, message):
        msg_box = QMessageBox()
        msg_box.setText(message)
        msg_box.exec_()

    def dump(self):
        print("-" * 40)
        for person in self.model.people:
            print(person.name, person.age)


# class View(QWidget):
#     def __init__(self):
#         super().__init__()

#         self.controller = None

#         self.init_ui()

#     def init_ui(self):
#         self.name_label = QLabel("Name:")
#         self.name_input = QLineEdit()
#         self.age_label = QLabel("Age:")
#         self.age_input = QLineEdit()
#         self.update_button = QPushButton("Update")

#         layout = QVBoxLayout()
#         layout.addWidget(self.name_label)
#         layout.addWidget(self.name_input)
#         layout.addWidget(self.age_label)
#         layout.addWidget(self.age_input)
#         layout.addWidget(self.update_button)

#         self.setLayout(layout)

#     def bind(self, controller):
#         self.controller = controller
#         self.update_button.clicked.connect(self.update_model)

#     def update_model(self):
#         name = self.name_input.text()
#         age = int(self.age_input.text())
#         self.controller.update_model(name, age)
#         self.controller.update_view()


class View(QWidget):
    def __init__(self):
        super().__init__()

        self.controller = None

        self.name_label = QLabel("Name:")
        self.name_input = QLineEdit()
        self.age_label = QLabel("Age:")
        self.age_input = QLineEdit()
        self.add_button = QPushButton("Add Person")
        self.edit_button = QPushButton("Edit Person")
        self.delete_button = QPushButton("Delete Person")
        self.add_child_button = QPushButton("Add Child")
        self.dump_button = QPushButton("Dump")
        self.tree_widget = QTreeWidget()
        self.tree_widget.setHeaderLabels(["Name", "Age"])

        layout = QVBoxLayout()
        layout.addWidget(self.name_label)
        layout.addWidget(self.name_input)
        layout.addWidget(self.age_label)
        layout.addWidget(self.age_input)
        layout.addWidget(self.add_button)
        layout.addWidget(self.edit_button)
        layout.addWidget(self.delete_button)
        layout.addWidget(self.add_child_button)
        layout.addWidget(self.dump_button)
        layout.addWidget(self.tree_widget)
        self.setLayout(layout)

    def set_controller(self, controller):
        self.controller = controller
        self.add_button.clicked.connect(self.controller.add_person)
        self.edit_button.clicked.connect(self.controller.edit_person)
        self.delete_button.clicked.connect(self.controller.delete_person)
        self.add_child_button.clicked.connect(self.controller.add_child)
        self.dump_button.clicked.connect(self.controller.dump)

    def clear_input(self):
        self.name_input.clear()
        self.age_input.clear()

    def update_tree(self):
        self.tree_widget.clear()
        for person in self.controller.model.people:
            item = QTreeWidgetItem(self.tree_widget)
            item.setText(0, person.name)
            item.setText(1, str(person.age))


# class MainWindow(QMainWindow):
#     def __init__(self):
#         super().__init__()

#         data = [
#            Nc("A", "B", "C"),
#            Nc("A", "B", "C"),
#            Nc("A", "B", "C"),
#            Nc("A", "B", "C"),
#            Nc("A", "B", "C"),
#         ]
#         self.table = NcTableModel(data)
#         print(self.table.rowCount(None))
#         print(self.table.columnCount(None))



def main():
    app = QApplication(sys.argv)

    main_window = QMainWindow()
    main_window.setWindowTitle("MVC Example")

    # model = Person()
    model = Model()
    view = View()
    Controller(model, view)

    main_window.setCentralWidget(view)
    main_window.show()

    # table = QTableView()
    # data = [
    #     Person('John Doe', 30),
    #     Person('Jane Doe', 25)
    # ]

    # model = PersonModel(data)
    # table.setModel(model)
    # table.show()

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
