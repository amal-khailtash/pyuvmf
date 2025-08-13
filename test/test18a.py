import jsonschema
import sys
import yaml

from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QSpinBox, QComboBox, QPushButton, QVBoxLayout, QWidget, QTextEdit,
    QLineEdit, QListWidget, QListWidgetItem
)
from PyQt5.QtCore import Qt

class YamlEditor(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("YAML Editor")
        self.setGeometry(100, 100, 800, 600)

        self.central_widget = QWidget(self)
        self.setCentralWidget(self.central_widget)

        self.layout = QVBoxLayout(self.central_widget)

        self.tree_widget = QTreeWidget(self)
        self.tree_widget.setHeaderLabels(["Property Name", "Property Value"])
        self.layout.addWidget(self.tree_widget)

        # self.text_edit = QTextEdit(self)
        # self.layout.addWidget(self.text_edit)

        self.add_button = QPushButton("Add Property", self)
        self.layout.addWidget(self.add_button)

        self.remove_button = QPushButton("Remove Property", self)
        self.layout.addWidget(self.remove_button)

        self.load_button = QPushButton("Load YAML", self)
        self.layout.addWidget(self.load_button)

        self.save_button = QPushButton("Save YAML", self)
        self.layout.addWidget(self.save_button)

        self.add_button.clicked.connect(self.add_property)
        self.remove_button.clicked.connect(self.remove_property)
        self.load_button.clicked.connect(self.load_yaml)
        self.save_button.clicked.connect(self.save_yaml)

        self.schema = {
            "type": "object",
            "additionalProperties": True  # Allow any property names and values
        }

        self.ui_elements = {}  # Dictionary to store property value widgets

    def load_yaml(self):
        try:
            with open("uvmf_data.yaml", "r") as file:
                data = yaml.safe_load(file)

            jsonschema.validate(data, self.schema)

            self.tree_widget.clear()
            self.ui_elements.clear()  # Clear the dictionary of property value widgets
            self.populate_tree_widget(data, self.tree_widget.invisibleRootItem())

        except (yaml.YAMLError, FileNotFoundError, jsonschema.exceptions.ValidationError) as e:
            # self.text_edit.setPlainText(f"Error: {str(e)}")
            print(f"Error: {str(e)}")

    def populate_tree_widget(self, data, parent_item):
        if isinstance(data, dict):
            for key, value in data.items():
                item = QTreeWidgetItem(parent_item)
                item.setText(0, key)
                item.setFlags(item.flags() | Qt.ItemIsEditable)  # Allow editing of property names

                widget = self.create_property_widget(value)
                self.ui_elements[item.text(0)] = widget  # Use property name as the key
                self.tree_widget.setItemWidget(item, 1, widget)

                if isinstance(value, (dict, list)):
                    self.populate_tree_widget(value, item)  # Recursively process nested dictionaries and lists
        elif isinstance(data, list):
            for i, item_value in enumerate(data):
                item = QTreeWidgetItem(parent_item)
                item.setText(0, str(i))
                item.setFlags(item.flags() | Qt.ItemIsEditable)  # Allow editing of property names

                widget = self.create_property_widget(item_value)
                self.ui_elements[item.text(0)] = widget  # Use the index as the key
                self.tree_widget.setItemWidget(item, 1, widget)

                if isinstance(item_value, (dict, list)):
                    self.populate_tree_widget(item_value, item)  # Recursively process nested dictionaries and lists

    def create_property_widget(self, value):
        if isinstance(value, bool):
            checkbox = QCheckBox()
            checkbox.setChecked(value)
            return checkbox
        elif isinstance(value, int):
            spinbox = QSpinBox()
            spinbox.setValue(value)
            return spinbox
        # elif isinstance(value, list):
        #     list_widget = QListWidget()
        #     for item in value:
        #         list_item = QListWidgetItem()
        #         list_item.setText(str(item))
        #         list_widget.addItem(list_item)
        #     return list_widget
        # elif isinstance(value, str):
        #     combobox = QComboBox()
        #     combobox.addItems(value.split("|"))  # Assume enumeration values are separated by |
        #     return combobox
        else:
            return QLineEdit(str(value))

    def add_property(self):
        selected_item = self.tree_widget.currentItem()
        if selected_item:
            new_item = QTreeWidgetItem(selected_item)
            new_item.setText(0, "New Property")
            new_item.setFlags(new_item.flags() | Qt.ItemIsEditable)

            default_value = ""
            widget = self.create_property_widget(default_value)
            self.ui_elements[new_item.text(0)] = widget  # Use property name as the key
            self.tree_widget.setItemWidget(new_item, 1, widget)

    def remove_property(self):
        selected_item = self.tree_widget.currentItem()
        if selected_item:
            property_name = selected_item.text(0)
            parent_item = selected_item.parent() or self.tree_widget.invisibleRootItem()
            parent_item.removeChild(selected_item)
            del self.ui_elements[property_name]  # Remove the widget from the dictionary

    def save_yaml(self):
        data = self.parse_tree_widget(self.tree_widget.invisibleRootItem())

        with open("your_yaml_file.yaml", "w") as file:
            yaml.dump(data, file)

    def parse_tree_widget(self, parent_item):
        data = {}
        for i in range(parent_item.childCount()):
            child_item = parent_item.child(i)
            property_name = child_item.text(0)  # Get the property name

            # Get the property value widget from the list
            property_widget = self.ui_elements[i]
            if isinstance(property_widget, QCheckBox):
                property_value = property_widget.isChecked()
            elif isinstance(property_widget, QSpinBox):
                property_value = property_widget.value()
            elif isinstance(property_widget, QListWidget):
                property_value = [property_widget.item(j).text() for j in range(property_widget.count())]
            elif isinstance(property_widget, QComboBox):
                property_value = property_widget.currentText()
            else:
                property_value = property_widget.text()

            if child_item.childCount() > 0:
                data[property_name] = self.parse_tree_widget(child_item)
            else:
                data[property_name] = property_value

        return data

def main():
    app = QApplication(sys.argv)
    editor = YamlEditor()
    editor.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
