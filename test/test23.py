import sys
import yaml
from PyQt5.QtWidgets import (
    QApplication,
    QMainWindow,
    QTreeView,
    QWidget,
    QFormLayout,
    QVBoxLayout,
    QLabel,
    QSpinBox,
    QLineEdit,
    QCheckBox,
    QPushButton,
    QDialog,
    QComboBox,
)
from PyQt5.QtCore import Qt, QModelIndex, QAbstractItemModel, QVariant


class YamlModel(QAbstractItemModel):
    def __init__(self, data, parent=None):
        super().__init__(parent)
        self.rootItem = YamlItem(None, None, data)

    def rowCount(self, parent):
        if not parent.isValid():
            parentItem = self.rootItem
        else:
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
                return item.key()
            elif index.column() == 1:
                return item.value()

        if role == Qt.EditRole:
            if index.column() == 1:
                return item.value()

        return QVariant()

    def setData(self, index, value, role):
        if role == Qt.EditRole and index.column() == 1:
            item = index.internalPointer()
            item.setValue(value)
            self.dataChanged.emit(index, index)
            return True
        return False

    def flags(self, index):
        if not index.isValid():
            return Qt.NoItemFlags
        return Qt.ItemIsEnabled | Qt.ItemIsSelectable | Qt.ItemIsEditable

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

    def getRootItem(self):
        return self.rootItem


class YamlItem:
    def __init__(self, parent, key, value):
        self.parentItem = parent
        self.itemData = [key, value]
        self.children = []

        if isinstance(value, dict):
            for k, v in value.items():
                self.children.append(YamlItem(self, k, v))
        elif isinstance(value, list):
            for i, item in enumerate(value):
                self.children.append(YamlItem(self, str(i), item))

    def child(self, row):
        return self.children[row]

    def childCount(self):
        return len(self.children)

    def data(self, column):
        return self.itemData[column]

    def key(self):
        return self.itemData[0]

    def value(self):
        return self.itemData[1]

    def setValue(self, value):
        self.itemData[1] = value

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

        self.edit_subtree_button = QPushButton("Edit Sub-Tree", self)
        self.layout.addWidget(self.edit_subtree_button)

        self.model = None

        self.load_button.clicked.connect(self.load_yaml)
        self.save_button.clicked.connect(self.save_yaml)

        self.edit_subtree_button.clicked.connect(self.edit_subtree)

    def load_yaml(self):
        try:
            with open("uvmf_data.yaml", "r") as file:
                data = yaml.safe_load(file)

            self.model = YamlModel(data)
            self.tree_view.setModel(self.model)

        except (yaml.YAMLError, FileNotFoundError) as e:
            self.show_error(f"Error: {str(e)}")

    def save_yaml(self):
        if self.model:
            root_item = self.model.getRootItem()
            data = self.parse_tree_item(root_item)
            with open("your_yaml_file.yaml", "w") as file:
                yaml.dump(data, file)

    def parse_tree_item(self, item):
        data = {}
        for row in range(item.childCount()):
            child = item.child(row)
            data[child.key()] = (
                self.parse_tree_item(child) if child.childCount() > 0 else child.value()
            )
        return data

    def show_error(self, message):
        self.statusBar().showMessage(message)

    def edit_subtree(self):
        index = self.tree_view.selectionModel().currentIndex()
        item = index.internalPointer()
        if item:
            if item.childCount() > 0:
                self.open_subtree_editor(item)

    def open_subtree_editor(self, item):
        dialog = SubtreeEditorDialog(item)
        if dialog.exec_() == QDialog.Accepted:
            value = dialog.getEditedValue()
            index = self.tree_view.selectionModel().currentIndex()
            self.model.setData(index, value, Qt.EditRole)


class SubtreeEditorDialog(QDialog):
    def __init__(self, item, parent=None):
        super().__init__(parent)

        self.setWindowTitle("Edit Sub-Tree")
        self.setGeometry(100, 100, 400, 200)

        self.layout = QVBoxLayout(self)

        self.label = QLabel(f"Editing '{item.key()}'")
        self.layout.addWidget(self.label)

        self.value_edit = QLineEdit(self)
        self.value_edit.setText(str(item.value()))
        self.layout.addWidget(self.value_edit)

        self.ok_button = QPushButton("OK", self)
        self.cancel_button = QPushButton("Cancel", self)

        self.layout.addWidget(self.ok_button)
        self.layout.addWidget(self.cancel_button)

        self.ok_button.clicked.connect(self.accept)
        self.cancel_button.clicked.connect(self.reject)

    def getEditedValue(self):
        return self.value_edit.text()


def main():
    app = QApplication(sys.argv)
    editor = YamlEditor()
    editor.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
