from __future__ import annotations
from PySide6.QtWidgets import QLineEdit
from PySide6.QtGui import QDoubleValidator
from PySide6.QtCore import QLocale


class NumericEdit(QLineEdit):
    def __init__(
        self,
        value: float = None,
        min_val: float = -1e12,
        max_val: float = 1e12,
        decimals: int = 12,
        notation: QDoubleValidator.Notation = QDoubleValidator.Notation.StandardNotation,
        parent=None,
    ):
        super().__init__(parent)
        self._decimals = int(decimals)
        self._notation = notation
        self._validator = QDoubleValidator(min_val, max_val, self._decimals, self)
        self._validator.setNotation(self._notation)
        self.setValidator(self._validator)
        if value is not None:
            self.setValue(value)

    # ----- public API -----
    def value(self) -> float | None:
        txt = self.text().strip()
        if not txt:
            return None
        # Parse with locale to accept both "." and "," depending on user locale
        try:
            val, ok = QLocale().toDouble(txt)  # PySide returns (value, ok)
        except TypeError:
            # some bindings may return just float; fall back to Python parsing
            try:
                val = float(txt)
                ok = True
            except ValueError:
                ok = False
        return val if ok else None

    def setValue(self, val: float) -> None:
        """Format according to current decimals & notation."""
        loc = QLocale()
        if self._notation == QDoubleValidator.Notation.StandardNotation:
            # fixed-point with N digits after the decimal point
            self.setText(loc.toString(float(val), "f", self._decimals))
        else:
            # scientific notation; N digits after decimal in mantissa
            self.setText(loc.toString(float(val), "e", self._decimals))

    # ----- config that stays in sync with the validator -----
    def setDecimals(self, n: int) -> None:
        self._decimals = int(n)
        # Newer Qt has setDecimals(); if missing, recreate the validator
        if hasattr(self._validator, "setDecimals"):
            self._validator.setDecimals(self._decimals)
        else:
            v = QDoubleValidator(
                self._validator.bottom(), self._validator.top(), self._decimals, self
            )
            v.setNotation(self._notation)
            self._validator = v
            self.setValidator(v)

    def decimals(self) -> int:
        return self._decimals

    def setNotation(self, notation: QDoubleValidator.Notation) -> None:
        self._notation = notation
        self._validator.setNotation(notation)

    def notation(self) -> QDoubleValidator.Notation:
        return self._notation
