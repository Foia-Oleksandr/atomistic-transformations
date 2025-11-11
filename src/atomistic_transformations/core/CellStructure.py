from pymatgen.core import Structure
from pymatgen.io.cif import CifWriter
from pymatgen.symmetry.analyzer import SpacegroupAnalyzer


class CellStructure:
    def __init__(self, structure: Structure):
        self.structure = structure
        self._analyse_symmetry()

    def info(self):
        parts = ["CELL_PARAMETERS"]

        for row in self.structure.lattice.matrix:
            parts.append("  " + " ".join(f"{x:8.6f}" for x in row))

        parts.append("")
        parts.append("ANGELS")
        parts.append("  alpha: {:8.6f}".format(self.structure.lattice.alpha))
        parts.append("  beta:  {:8.6f}".format(self.structure.lattice.beta))
        parts.append("  gamma: {:8.6f}".format(self.structure.lattice.gamma))

        parts.append("")
        parts.append("ATOMIC_POSITIONS")
        for site in self.structure.sites:
            x, y, z = site.frac_coords
            parts.append(
                "  {:s}  {:8.6f} {:8.6f} {:8.6f}".format(site.species_string, x, y, z)
            )

        parts.append("")
        parts.append("SYMMETRY")
        parts.append(self.get_symmetry_info())

        return "\n".join(parts)

    def get_symmetry_info(self):
        symmetry_info = [
            f"  Space group symbol:   {self.space_group}",
            f"  International number: {self.space_group_number}",
            f"  Symmetry operations count:   {len(self.sym_ops)}",
            "  Symmetry equivalent positions\n  expressed as functions of x, y, z.",
        ]

        rows = []
        for op in self.sym_ops:
            parts = [p.strip() for p in op.as_xyz_str().split(",")]
            while len(parts) < 3:
                parts.append("")
            rows.append(parts)

        w_x = max(len(r[0]) for r in rows)
        w_y = max(len(r[1]) for r in rows)
        w_z = max(len(r[2]) for r in rows)

        for i, (x, y, z) in enumerate(rows, 1):
            symmetry_info.append(f"  {i:2d}: {x:>{w_x}s}, {y:>{w_y}s}, {z:>{w_z}s}")

        return "\n".join(symmetry_info) + "\n"

    def get_cif_content(self):
        writer = self._get_cif_writer()
        return str(writer)

    def save_cif_file(self, file_path):
        writer = self._get_cif_writer()
        writer.write_file(file_path)

    def _get_cif_writer(self):
        return CifWriter(
            self.structure,
            symprec=1e-3,  # determines symmetry detection tolerance
            angle_tolerance=5,  # optional (°)
            refine_struct=True,  # makes it write the conventional cell + sym ops
            significant_figures=8,  # precision for formatting of floats
        )

    def _analyse_symmetry(self):
        analyzer = SpacegroupAnalyzer(self.structure, symprec=1e-3)
        self.sym_ops = analyzer.get_symmetry_operations()
        self.space_group = analyzer.get_space_group_symbol()
        self.space_group_number = analyzer.get_space_group_number()
