from PySide6.QtGui import QAction, QFont
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtWidgets import (
    QMainWindow,
    QMessageBox,
    QVBoxLayout,
    QWidget,
    QTextEdit,
    QBoxLayout,
    QHBoxLayout,
)

from src.atomistic_transformations._version import __version__
from src.atomistic_transformations.view.SceneController import SceneController


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.scene_controller = SceneController(self)
        self.atom_view = None
        self.left_text_edit = None
        self.right_text_edit = None
        self.center_text_edit = None

        self.setWindowTitle("Cell transformation - v." + __version__)
        self.resize(900, 700)

        self._create_menu_bar()

        main_layout = QHBoxLayout()
        main_layout.addLayout(self._create_edit_structure_area())
        main_layout.addWidget(self._create_atom_view())

        container = QWidget()
        container.setLayout(main_layout)
        self.setCentralWidget(container)

    def _create_menu_bar(self):
        menu_bar = self.menuBar()

        # ----- File Menu -----
        file_menu = menu_bar.addMenu("&File")

        open_action = QAction("Open...", self)
        open_action.triggered.connect(self.open_file)

        save_as_action = QAction("Save As...", self)
        save_as_action.triggered.connect(self.save_as_file)

        exit_action = QAction("Exit", self)
        exit_action.triggered.connect(self.close)

        # Add actions to a menu
        file_menu.addAction(open_action)
        file_menu.addAction(save_as_action)
        file_menu.addSeparator()
        file_menu.addAction(exit_action)

        # ----- Help Menu -----
        help_menu = menu_bar.addMenu("&Help")
        about_action = QAction("About", self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)

    def open_file(self):
        self.scene_controller.open_cif_file()
        self.scene_controller.update_cell_structure()
        self.scene_controller.show_info()
        self.scene_controller.show_atoms()

    def save_as_file(self):
        filepath = self.scene_controller.get_save_as_filename()
        if filepath:
            self.scene_controller.save_cif_file(filepath)

    def show_about(self):
        QMessageBox.about(
            self,
            "About",
            "Standalone scripts for manipulating supercell transformations v"
            + __version__,
        )

    def _create_edit_structure_area(self) -> QBoxLayout:
        font = QFont(
            "Courier New"
        )  # or "Monospace", "Liberation Mono", "DejaVu Sans Mono"
        font.setStyleHint(
            QFont.StyleHint.Monospace
        )  # ensure Qt treats it as fixed-width

        self.left_text_edit = QTextEdit()
        self.left_text_edit.setFont(font)
        self.left_text_edit.setReadOnly(True)
        self.left_text_edit.setMaximumWidth(350)
        self.left_text_edit.setLineWrapMode(QTextEdit.LineWrapMode.NoWrap)

        self.right_text_edit = QTextEdit()
        self.right_text_edit.setFont(font)
        self.right_text_edit.setReadOnly(True)
        self.right_text_edit.setMaximumWidth(350)
        self.right_text_edit.setLineWrapMode(QTextEdit.LineWrapMode.NoWrap)

        self.center_text_edit = QTextEdit()
        self.center_text_edit.setFont(font)
        self.center_text_edit.setReadOnly(True)
        self.center_text_edit.setMaximumHeight(42)
        self.center_text_edit.setMaximumWidth(350 + 350 + 3)

        self.center_text_edit.setPlaceholderText(
            "Select a file to open or click 'Open...' to load a CIF file."
        )

        layout_horizontal = QHBoxLayout()
        layout_horizontal.addWidget(self.left_text_edit)
        layout_horizontal.addWidget(self.right_text_edit)

        layout_vertical = QVBoxLayout()
        layout_vertical.addWidget(self.center_text_edit)

        layout_vertical.addLayout(layout_horizontal)

        return layout_vertical

    def _create_atom_view(self) -> QWidget:
        self.atom_view = QWebEngineView()
        self.atom_view.setHtml("<h1>Atom view</h1>")
        return self.atom_view
