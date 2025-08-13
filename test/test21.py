import sys
import yaml
import jsonschema
from PyQt5.QtWidgets import (
    QApplication,
    QMainWindow,
    QTreeWidget,
    QTreeWidgetItem,
    QCheckBox,
    QSpinBox,
    QComboBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
    QTextEdit,
    QLineEdit,
    QTableWidget,
    QTableWidgetItem,
    QDialog,
    QFormLayout,
    QLabel,
    QPlainTextEdit,
    QListView,
    QGridLayout,
)
from PyQt5.QtCore import Qt
from PyQt5.QtCore import QStringListModel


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
        self.tree_widget.setEditTriggers(
            QTreeWidget.NoEditTriggers
        )  # Disable editing for this example
        self.layout.addWidget(self.tree_widget)

        # self.text_edit = QTextEdit(self)
        # self.layout.addWidget(self.text_edit)

        self.add_button = QPushButton("Add Property", self)
        self.layout.addWidget(self.add_button)

        self.remove_button = QPushButton("Remove Property", self)
        self.layout.addWidget(self.remove_button)

        self.edit_button = QPushButton("Edit Sub-Tree", self)
        self.layout.addWidget(self.edit_button)

        self.add_button.clicked.connect(self.add_property)
        self.remove_button.clicked.connect(self.remove_property)
        self.edit_button.clicked.connect(self.edit_sub_tree)

        self.load_button = QPushButton("Load YAML", self)
        self.layout.addWidget(self.load_button)

        self.save_button = QPushButton("Save YAML", self)
        self.layout.addWidget(self.save_button)

        self.add_button.clicked.connect(self.add_property)
        self.remove_button.clicked.connect(self.remove_property)
        self.edit_button.clicked.connect(self.edit_sub_tree)
        self.load_button.clicked.connect(self.load_yaml)
        self.save_button.clicked.connect(self.save_yaml)

        self.schema = {
            "type": "object",
            "additionalProperties": True,  # Allow any property names and values
        }

    def load_yaml(self):
        try:
            with open("uvmf_data.yaml", "r") as file:
                data = yaml.safe_load(file)

            jsonschema.validate(data, self.schema)

            self.tree_widget.clear()
            self.populate_tree_widget(
                data, self.tree_widget.invisibleRootItem(), parent_key=""
            )

        except (
            yaml.YAMLError,
            FileNotFoundError,
            jsonschema.exceptions.ValidationError,
        ) as e:
            # self.text_edit.setPlainText(f"Error: {str(e)}")
            print(f"Error: {str(e)}")

    def populate_tree_widget(self, data, parent_item, parent_key):
        if isinstance(data, dict):
            for key, value in data.items():
                item = QTreeWidgetItem(parent_item)
                item.setText(0, key)

                if isinstance(value, (dict, list)):
                    self.populate_tree_widget(
                        value,
                        item,
                        parent_key=f"{parent_key}.{key}" if parent_key else key,
                    )  # Recursively process nested dictionaries and lists
                else:
                    if isinstance(value, list):
                        self.create_array_table_widget(item, value)
                    else:
                        item.setText(1, str(value))

    def create_array_table_widget(self, item, array_data):
        sub_table_widget = QTableWidget()
        sub_table_widget.setRowCount(len(array_data))
        sub_table_widget.setColumnCount(1)
        sub_table_widget.setHorizontalHeaderLabels(["Property Value"])
        sub_table_widget.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.populate_table_widget(array_data, sub_table_widget)
        item_layout = QVBoxLayout()
        item_layout.addWidget(sub_table_widget)
        item_widget = QWidget()
        item_widget.setLayout(item_layout)
        self.tree_widget.setItemWidget(item, 1, item_widget)

    def populate_table_widget(self, data, table_widget):
        for row, item in enumerate(data):
            table_widget.setItem(row, 0, QTableWidgetItem(str(item)))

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

    def edit_sub_tree(self):
        selected_item = self.tree_widget.currentItem()
        if selected_item:
            sub_tree_data = self.parse_tree_widget(selected_item)
            self.open_sub_tree_editor(sub_tree_data)

    def open_sub_tree_editor(self, data):
        dialog = SubTreeEditorDialog(data, self)
        dialog.exec_()

    def parse_tree_widget(self, parent_item):
        data = {}
        for row in range(parent_item.childCount()):
            item = parent_item.child(row)
            widget = self.tree_widget.itemWidget(item, 1)
            property_name = item.text(0)
            if isinstance(widget, QTableWidget):
                data[property_name] = self.parse_table_widget(widget)
            else:
                data[property_name] = item.text(1)

        return data

    def parse_table_widget(self, widget):
        data = []
        for row in range(widget.rowCount()):
            item = widget.item(row, 0)
            data.append(item.text())

        return data

    def save_yaml(self):
        data = self.parse_tree_widget(self.tree_widget.invisibleRootItem())

        with open("your_yaml_file.yaml", "w") as file:
            yaml.dump(data, file)


class SubTreeEditorDialog(QDialog):
    def __init__(self, data, parent=None):
        super(SubTreeEditorDialog, self).__init__(parent)

        self.setWindowTitle("Edit Sub-Tree")
        self.setGeometry(100, 100, 400, 300)

        self.layout = QVBoxLayout(self)

        self.form_layout = QFormLayout()

        for key, value in data.items():
            label = QLabel(key)
            if isinstance(value, list):
                list_model = QStringListModel(value)
                list_view = QListView()
                list_view.setModel(list_model)
                self.form_layout.addRow(label, list_view)
            else:
                text_edit = QPlainTextEdit(str(value))
                self.form_layout.addRow(label, text_edit)

        self.layout.addLayout(self.form_layout)

        self.save_button = QPushButton("Save", self)
        self.layout.addWidget(self.save_button)

        self.save_button.clicked.connect(self.save_sub_tree)

    def save_sub_tree(self):
        sub_tree_data = {}
        for i in range(self.form_layout.rowCount()):
            item = self.form_layout.itemAt(i, QFormLayout.FieldRole)
            label = self.form_layout.itemAt(i, QFormLayout.LabelRole).widget()
            if isinstance(item.widget(), QPlainTextEdit):
                value = item.widget().toPlainText()
            else:
                value = item.widget().model().stringList()
            sub_tree_data[label.text()] = value
        self.sub_tree_data = sub_tree_data
        self.accept()


def main():
    app = QApplication(sys.argv)
    editor = YamlEditor()
    editor.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
