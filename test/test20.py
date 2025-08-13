import sys
import yaml
import jsonschema
from PyQt5.QtWidgets import (
    QApplication,
    QMainWindow,
    QTreeView,
    QAbstractItemView,
    QComboBox,
    QSpinBox,
    QCheckBox,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)
from PyQt5.QtCore import (
    Qt,
    QAbstractItemModel,
    QModelIndex,
    QVariant,
    Qt,
    QAbstractTableModel,
)


class YamlTreeModel(QAbstractItemModel):
    def __init__(self, yaml_data, schema, parent=None):
        super().__init__(parent)
        self.rootItem = YamlTreeItem(yaml_data, schema)

    def rowCount(self, parent):
        if not parent.isValid():
            return self.rootItem.childCount()
        parentItem = parent.internalPointer()
        return parentItem.childCount()

    def columnCount(self, parent):
        return 2

    def data(self, index, role):
        if not index.isValid():
            return QVariant()

        item = index.internalPointer()

        if role == Qt.DisplayRole:
            if index.column() == 0:
                return str(item.data(0))
            elif index.column() == 1:
                return str(item.data(1))

        return QVariant()

    def flags(self, index):
        if not index.isValid():
            return Qt.NoItemFlags

        return Qt.ItemIsEnabled | Qt.ItemIsSelectable

    def headerData(self, section, orientation, role):
        if role == Qt.DisplayRole:
            if orientation == Qt.Horizontal:
                if section == 0:
                    return "Property Name"
                elif section == 1:
                    return "Property Value"

    def index(self, row, column, parent):
        if not parent.isValid():
            parentItem = self.rootItem
        else:
            parentItem = parent.internalPointer()

        childItem = parentItem.child(row)
        if childItem:
            return self.createIndex(row, column, childItem)
        return QModelIndex()

    def parent(self, index):
        if not index.isValid():
            return QModelIndex()

        childItem = index.internalPointer()
        parentItem = childItem.parent()

        if parentItem == self.rootItem:
            return QModelIndex()

        return self.createIndex(parentItem.row(), 0, parentItem)


class YamlTreeItem:
    def __init__(self, data, schema, parent=None):
        self.parentItem = parent
        self.itemData = [data, None]  # [Property Name, Property Value]
        self.children = []

        if isinstance(data, dict):
            for key, value in data.items():
                if isinstance(value, (dict, list)):
                    self.children.append(YamlTreeItem(value, schema, self))
                else:
                    self.children.append(YamlTreeItem(value, schema, self))
        elif isinstance(data, list):
            for item in data:
                if isinstance(item, (dict, list)):
                    self.children.append(YamlTreeItem(item, schema, self))
                else:
                    self.children.append(YamlTreeItem(item, schema, self))

    def child(self, row):
        return self.children[row]

    def childCount(self):
        return len(self.children)

    def data(self, column):
        return self.itemData[column]

    def parent(self):
        return self.parentItem

    def row(self):
        if self.parentItem:
            return self.parentItem.children.index(self)


class YamlEditor(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("YAML Editor")
        self.setGeometry(100, 100, 800, 600)

        self.central_widget = QWidget(self)
        self.setCentralWidget(self.central_widget)

        self.layout = QVBoxLayout(self.central_widget)

        self.tree_view = QTreeView(self)
        self.layout.addWidget(self.tree_view)

        self.load_button = QPushButton("Load YAML", self)
        self.layout.addWidget(self.load_button)

        self.save_button = QPushButton("Save YAML", self)
        self.layout.addWidget(self.save_button)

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

            self.model = YamlTreeModel(data, self.schema, parent=None)
            self.tree_view.setModel(self.model)

        except (
            yaml.YAMLError,
            FileNotFoundError,
            jsonschema.exceptions.ValidationError,
        ) as e:
            self.show_error(f"Error: {str(e)}")

    def save_yaml(self):
        rootItem = self.model.rootItem
        data = self.parse_tree_item(rootItem)
        with open("your_yaml_file.yaml", "w") as file:
            yaml.dump(data, file)

    def parse_tree_item(self, item):
        data = item.data(0)

        if item.childCount() > 0:
            data = {}
            for row in range(item.childCount()):
                child = item.child(row)
                data[child.data(0)] = self.parse_tree_item(child)
        return data

    def show_error(self, message):
        self.statusBar().showMessage(message)


def main():
    app = QApplication(sys.argv)
    editor = YamlEditor()
    editor.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
