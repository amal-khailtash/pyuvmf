import sys
import yaml
import jsonschema

from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeView, QTreeWidget, QTreeWidgetItem, QCheckBox, QSpinBox, QPushButton, QVBoxLayout, QWidget, QTextEdit, QLabel
from PyQt5.QtCore import Qt


class YamlEditor(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("YAML Editor")
        self.setGeometry(100, 100, 800, 600)

        self.central_widget = QWidget(self)
        self.setCentralWidget(self.central_widget)

        self.layout = QVBoxLayout(self.central_widget)

        # self.tree_widget = QTreeView(self)
        self.tree_widget = QTreeWidget(self)
        self.layout.addWidget(self.tree_widget)

        self.text_edit = QTextEdit(self)
        self.layout.addWidget(self.text_edit)

        self.load_button = QPushButton("Load YAML", self)
        self.layout.addWidget(self.load_button)

        self.save_button = QPushButton("Save YAML", self)
        self.layout.addWidget(self.save_button)

        self.load_button.clicked.connect(self.load_yaml)
        self.save_button.clicked.connect(self.save_yaml)

        self.schema = {
            "type": "object",
            "properties": {
                "name": {"type": "string"},
                "enabled": {"type": "boolean"},
                "value": {"type": "integer"}
            },
            "required": ["name"],
            "additionalProperties": False
        }

        # with open('uvmf_schema.yaml', 'r') as f:
        #     self.schema = yaml.safe_load(f)

        self.ui_elements = []

    def load_yaml(self):
        try:
            with open("your_yaml_file.yaml", "r") as file:
                data = yaml.safe_load(file)

            jsonschema.validate(data, self.schema)

            self.ui_elements.clear()
            self.tree_widget.clear()

            root_item = QTreeWidgetItem(self.tree_widget)
            self.populate_tree_widget(data, root_item)

        except (yaml.YAMLError, FileNotFoundError, jsonschema.exceptions.ValidationError) as e:
            self.text_edit.setPlainText(f"Error: {str(e)}")

    def populate_tree_widget(self, data, parent_item):
        for key, value in data.items():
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

    def save_yaml(self):
        data = {}
        for key, widget in self.ui_elements:
            if isinstance(widget, QCheckBox):
                data[key] = widget.isChecked()
            elif isinstance(widget, QSpinBox):
                data[key] = widget.value()

        with open("your_yaml_file.yaml", "w") as file:
            yaml.dump(data, file)

def main():
    app = QApplication(sys.argv)
    editor = YamlEditor()
    editor.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
