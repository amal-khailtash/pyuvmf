import sys
import yaml
import jsonschema
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QSpinBox, QComboBox, QPushButton, QVBoxLayout, QWidget, QTextEdit,
    QLineEdit, QTableWidget, QTableWidgetItem, QHBoxLayout, QAbstractItemView, QHeaderView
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
        # self.tree_widget.setEditTriggers(QAbstractItemView.AllEditTriggers)  # Allow editing of items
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

    def load_yaml(self):
        try:
            with open("uvmf_data.yaml", "r") as file:
                data = yaml.safe_load(file)

            jsonschema.validate(data, self.schema)

            self.tree_widget.clear()
            self.populate_tree_widget(data, self.tree_widget.invisibleRootItem(), parent_key='')

        except (yaml.YAMLError, FileNotFoundError, jsonschema.exceptions.ValidationError) as e:
            # self.text_edit.setPlainText(f"Error: {str(e)}")
            print(f"Error: {str(e)}")

    def populate_tree_widget(self, data, parent_item, parent_key):
        if isinstance(data, dict):
            for key, value in data.items():
                item = QTreeWidgetItem(parent_item)
                item.setText(0, key)

                if isinstance(value, (dict, list)):
                    self.populate_tree_widget(value, item, parent_key=f"{parent_key}.{key}" if parent_key else key)  # Recursively process nested dictionaries and lists
                else:
                    if isinstance(value, list):
                        self.create_array_table_widget(item, value)
                    else:
                        widget = self.create_property_widget(value)
                        if isinstance(value, bool):
                            item.setText(1, "")  # Clear the property value text
                        else:
                            item.setText(1, str(value))  # Set property value for the current item
                        self.tree_widget.setItemWidget(item, 1, widget)
        elif isinstance(data, list):
            for i, item_value in enumerate(data):
                item = QTreeWidgetItem(parent_item)
                item.setText(0, str(i))
                self.create_array_table_widget(item, item_value)

    def create_property_widget(self, value):
        if isinstance(value, bool):
            checkbox = QCheckBox()
            checkbox.setChecked(value)
            return checkbox
        elif isinstance(value, int):
            spinbox = QSpinBox()
            spinbox.setValue(value)
            return spinbox
        # elif isinstance(value, str):
        #     combobox = QComboBox()
        #     combobox.addItems(value.split("|"))  # Assume enumeration values are separated by |
        #     return combobox
        else:
            line_edit = QLineEdit(str(value))
            return line_edit

    def create_array_table_widget(self, item, array_data):
        sub_table_widget = QTableWidget()
        sub_table_widget.setColumnCount(2)
        sub_table_widget.setHorizontalHeaderLabels(["Property Name", "Property Value"])
        sub_table_widget.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.populate_table_widget(array_data, sub_table_widget)
        item_layout = QVBoxLayout()
        item_layout.addWidget(sub_table_widget)
        item_widget = QWidget()
        item_widget.setLayout(item_layout)
        self.tree_widget.setItemWidget(item, 1, item_widget)

    def populate_table_widget(self, data, table_widget):
        table_widget.setRowCount(len(data))
        for row, item in enumerate(data):
            if isinstance(item, dict):
                for key, value in item.items():
                    table_widget.setItem(row, 0, QTableWidgetItem(key))
                    widget = self.create_property_widget(value)
                    table_widget.setCellWidget(row, 1, widget)

    def add_property(self):
        selected_item = self.tree_widget.currentItem()
        if selected_item:
            widget = self.create_property_widget("")
            self.tree_widget.setItemWidget(selected_item, 1, widget)

    def remove_property(self):
        selected_item = self.tree_widget.currentItem()
        if selected_item:
            parent_item = selected_item.parent() or self.tree_widget.invisibleRootItem()
            parent_item.removeChild(selected_item)

    def save_yaml(self):
        data = self.parse_tree_widget(self.tree_widget.invisibleRootItem())

        with open("your_yaml_file.yaml", "w") as file:
            yaml.dump(data, file)

    def parse_tree_widget(self, parent_item):
        data = {}
        for row in range(parent_item.childCount()):
            item = parent_item.child(row, 0)
            widget = self.tree_widget.itemWidget(item, 1)
            property_name = item.text(0)
            if isinstance(widget, QCheckBox):
                property_value = widget.isChecked()
            elif isinstance(widget, QSpinBox):
                property_value = widget.value()
            elif isinstance(widget, QComboBox):
                property_value = widget.currentText()
            elif isinstance(widget, QLineEdit):
                property_value = widget.text()
            elif isinstance(widget, QWidget):
                property_value = self.parse_array_table_widget(widget)
            else:
                property_value = None

            data[property_name] = property_value

        return data

    def parse_array_table_widget(self, widget):
        array_data = []
        for row in range(widget.rowCount()):
            property_name_item = widget.item(row, 0)
            widget_item = widget.cellWidget(row, 1)
            property_name = property_name_item.text()
            if isinstance(widget_item, QCheckBox):
                property_value = widget_item.isChecked()
            elif isinstance(widget_item, QSpinBox):
                property_value = widget_item.value()
            elif isinstance(widget_item, QComboBox):
                property_value = widget_item.currentText()
            elif isinstance(widget_item, QLineEdit):
                property_value = widget_item.text()
            else:
                property_value = None

            item_data = {property_name: property_value}
            array_data.append(item_data)

        return array_data

def main():
    app = QApplication(sys.argv)
    editor = YamlEditor()
    editor.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
