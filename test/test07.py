import sys
import yaml
import jsonschema
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QSpinBox, QComboBox, QPushButton, QVBoxLayout, QWidget, QTextEdit,
    QLineEdit, QFormLayout, QListWidget, QListWidgetItem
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

        self.text_edit = QTextEdit(self)
        self.layout.addWidget(self.text_edit)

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

        # with open('uvmf_schema.yaml', 'r') as f:
        #     self.schema = yaml.safe_load(f)

        self.ui_elements = []

    def load_yaml(self):
        try:
            with open("uvmf_data.yaml", "r") as file:
                data = yaml.safe_load(file)

            jsonschema.validate(data, self.schema)

            self.tree_widget.clear()
            self.ui_elements.clear()  # Clear the list of property value widgets

            # root_item = QTreeWidgetItem(self.tree_widget)
            self.populate_tree_widget(data, self.tree_widget.invisibleRootItem())

        except (yaml.YAMLError, FileNotFoundError, jsonschema.exceptions.ValidationError) as e:
            self.text_edit.setPlainText(f"Error: {str(e)}")

    def populate_tree_widget(self, data, parent_item):
        for key, value in data.items():
            item = QTreeWidgetItem(parent_item)
            item.setText(0, key)
            item.setFlags(item.flags() | Qt.ItemIsEditable)  # Allow editing of property names

            if isinstance(value, dict):
                item = QTreeWidgetItem(parent_item)
                item.setText(0, key)
                self.populate_tree_widget(value, item)
            elif isinstance(value, bool):
                checkbox = QCheckBox(self.tree_widget)
                checkbox.setChecked(value)
                self.tree_widget.setItemWidget(parent_item, 1, checkbox)
                self.ui_elements.append((key, checkbox))
            elif isinstance(value, int):
                spinbox = QSpinBox(self.tree_widget)
                spinbox.setValue(value)
                self.tree_widget.setItemWidget(parent_item, 1, spinbox)
                self.ui_elements.append((key, spinbox))
            else:
                item.setText(1, str(value))

    def add_property(self):
        selected_item = self.tree_widget.currentItem()
        if selected_item:
            new_item = QTreeWidgetItem(selected_item)
            new_item.setText(0, "New Property")
            new_item.setFlags(new_item.flags() | Qt.ItemIsEditable)

    def remove_property(self):
        selected_item = self.tree_widget.currentItem()
        if selected_item and selected_item.parent():
            parent_item = selected_item.parent()
            parent_item.removeChild(selected_item)

    def save_yaml(self):
        data = self.parse_tree_widget(self.tree_widget.invisibleRootItem())

        with open("your_yaml_file.yaml", "w") as file:
            yaml.dump(data, file)

    def parse_tree_widget(self, parent_item):
        data = {}
        for i in range(parent_item.childCount()):
            child_item = parent_item.child(i)
            property_name = child_item.text(0)
            property_value = child_item.text(1)

            if child_item.childCount() > 0:
                data[property_name] = self.parse_tree_widget(child_item)
            else:
                # Assume values are stored as strings in the tree
                try:
                    property_value = int(property_value)
                except ValueError:
                    if property_value.lower() == "true":
                        property_value = True
                    elif property_value.lower() == "false":
                        property_value = False

                data[property_name] = property_value

        return data

def main():
    app = QApplication(sys.argv)
    editor = YamlEditor()
    editor.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
