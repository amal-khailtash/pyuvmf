import sys
import yaml

from PyQt5.QtWidgets import QApplication, QTreeView, QFileSystemModel
from PyQt5.QtCore import QDir


class YamlModel(QFileSystemModel):
    def __init__(self, parent=None):
        super().__init__(parent)

    def load(self, filename):
        with open(filename, 'r') as stream:
            try:
                self._data = yaml.safe_load(stream)
            except yaml.YAMLError as exc:
                print(exc)

    def data(self, index, role):
        # Override this method to return the data from your YAML file
        pass

    def setData(self, index, value, role):
        # Override this method to save changes back to your YAML file
        pass


def main():
    app = QApplication(sys.argv)

    model = YamlModel()
    model.load('uvmf_data.yaml')

    tree = QTreeView()
    tree.setModel(model)
    tree.setWindowTitle("YAML Editor")
    tree.show()

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
