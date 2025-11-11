import os
from io import StringIO

import py3Dmol
from PySide6.QtWidgets import QFileDialog, QMessageBox
from pymatgen.core import Structure

from src.atomistic_transformations.core.CellStructure import CellStructure
from src.atomistic_transformations.view import MainWindow


class SceneController:
    def __init__(self, parent: MainWindow):
        self.file_path = None
        self.cell_structure = None
        self.structure = None
        self.parent = parent

    def open_cif_file(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self.parent, "Open Text File", "", "Text Files (*.cif);;All Files (*)"
        )

        if file_path:
            try:
                self.file_path = file_path
                self.structure = Structure.from_file(file_path)

                self.parent.statusBar().showMessage(f"Loaded: {file_path}")

                self.parent.center_text_edit.setPlainText(f"{file_path}")
                filename = os.path.basename(file_path)
                self.parent.setWindowTitle(
                    f"Cell transformation - v.{MainWindow.__version__} - {filename}"
                )

            except Exception as e:
                QMessageBox.critical(self.parent, "Error", f"Could not open file:\n{e}")

    def update_cell_structure(self):
        if self.structure:
            self.cell_structure = CellStructure(self.structure)

    def show_info(self):
        if self.cell_structure:
            text = self.cell_structure.info()
            self.parent.left_text_edit.setPlainText(text)
            self.parent.right_text_edit.setPlainText(
                self.cell_structure.get_cif_content()
            )

    def show_atoms(self):
        if not self.structure:
            return

        # Create 3Dmol viewer
        view = py3Dmol.view()
        view.addModel(self.cell_structure.get_cif_content(), "cif")

        view.setStyle(
            {},
            {
                "sphere": {"scale": 0.28},  # atom spheres
                "stick": {"radius": 0.15},  # bonds
            },
        )

        view.zoomTo()

        html = self.to_html(view)

        self.parent.atom_view.setHtml(html)

    @staticmethod
    def to_html(view) -> str:
        buf = StringIO()
        view.write_html(buf)
        return buf.getvalue()

    def get_save_as_filename(self):
        if not self.cell_structure:
            return None

        dirname = os.path.dirname(self.file_path)
        file_name = os.path.basename(self.file_path)
        name, ext = os.path.splitext(file_name)
        default_save_file_path = os.path.join(dirname, f"{name}_transformed{ext}")
        save_file_path, selected_filter = QFileDialog.getSaveFileName(
            parent=self.parent,
            caption="Save CIF File",
            dir=default_save_file_path,  # initial directory
            filter="CIF Files (*.cif);;All Files (*)",
        )

        if not save_file_path:
            return None

        # --- Check if file already exists ---
        if os.path.exists(save_file_path):
            reply = QMessageBox.question(
                self.parent,
                "Overwrite File?",
                f"The file '{os.path.basename(save_file_path)}' already exists.\n\n"
                "Do you want to overwrite it?",
                QMessageBox.StandardButton.Ok | QMessageBox.StandardButton.Cancel,
                QMessageBox.StandardButton.Cancel,
            )
            if reply != QMessageBox.StandardButton.Ok:
                return None

        return save_file_path

    def save_cif_file(self, save_file_path: str):
        try:
            self.cell_structure.save_cif_file(save_file_path)
        except Exception as e:
            QMessageBox.critical(self.parent, "Error", f"Failed to save CIF:\n{e}")
            return

        QMessageBox.information(
            self.parent,
            "File Saved",
            f"CIF file successfully saved to:\n{save_file_path}",
        )
