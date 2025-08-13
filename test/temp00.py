import sys
from PyQt5.QtWidgets import (
    QApplication,
    QMainWindow,
    QVBoxLayout,
    QWidget,
    QTreeView,
    QListView,
    QTextEdit,
)
# from PyQt5.QtCore import QDir, Qt
from PyQt5.QtGui import QStandardItemModel, QStandardItem


class MainWindow(QMainWindow):
    def __init__(self):
        super(MainWindow, self).__init__()

        # Create a standard item model
        self.model = QStandardItemModel()
        self.model.setHorizontalHeaderLabels(["Name", "Description"])

        # Add some items to the model
        for i in range(10):
            name_item = QStandardItem(f"Item {i}")
            desc_item = QStandardItem(f"This is item {i}")
            self.model.appendRow([name_item, desc_item])

        # Create the tree view
        self.tree = QTreeView()
        self.tree.setModel(self.model)

        # Create the list view
        self.list = QListView()
        self.list.setModel(self.model)

        # Create the text edit
        self.text = QTextEdit()
        self.text.setReadOnly(True)

        # Update the text edit whenever the current selection changes
        self.tree.selectionModel().selectionChanged.connect(self.update_text)
        self.list.selectionModel().selectionChanged.connect(self.update_text)

        # Create the layout and add the widgets
        layout = QVBoxLayout()
        layout.addWidget(self.tree)
        layout.addWidget(self.list)
        layout.addWidget(self.text)

        # Create the central widget and set the layout
        central_widget = QWidget()
        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)

    def update_text(self):
        # Get the currently selected item and update the text edit
        index = self.sender().currentIndex()
        item = self.model.itemFromIndex(index)
        if item:
            self.text.setText(item.text())


def main():
    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
