from qtpy.QtCore import Slot
from qtpy.QtWidgets import (
    QApplication,
    QDialog,
    QTableWidget,
    QTableWidgetItem,
    QPushButton,
    QGridLayout,
)


class WidgetGallery(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.table = QTableWidget(10, 3)
        col_1 = QTableWidgetItem("first_col")
        col_2 = QTableWidgetItem("second_col")

        deleteButton = QPushButton("delete_this_row")
        deleteButton.clicked.connect(self.deleteClicked)

        self.table.setItem(0, 0, col_1)
        self.table.setItem(0, 1, col_2)
        self.table.setCellWidget(0, 2, deleteButton)

        self.mainLayout = QGridLayout(self)
        self.mainLayout.addWidget(self.table)

    @Slot()
    def deleteClicked(self):
        button = self.sender()
        if button:
            row = self.table.indexAt(button.pos()).row()
            self.table.removeRow(row)


if __name__ == "__main__":
    import sys

    app = QApplication(sys.argv)
    w = WidgetGallery()
    w.show()
    sys.exit(app.exec_())
