def get_dark_theme():
    return """
    QMainWindow {
        background-color: #0a0e1a;
    }
    QWidget {
        background-color: #0a0e1a;
        color: #e0e6f0;
        font-family: 'Segoe UI', Arial;
        font-size: 13px;
    }
    QLabel#title {
        font-size: 22px;
        font-weight: bold;
        color: #00d4aa;
        padding: 10px;
    }
    QLabel#section {
        font-size: 14px;
        font-weight: bold;
        color: #7eb8f7;
        padding: 5px 0px;
    }
    QLineEdit, QSpinBox {
        background-color: #141929;
        border: 1px solid #2a3550;
        border-radius: 6px;
        padding: 7px 12px;
        color: #e0e6f0;
        font-size: 13px;
    }
    QLineEdit:focus, QSpinBox:focus {
        border: 1px solid #00d4aa;
    }
    QComboBox {
        background-color: #141929;
        border: 1px solid #2a3550;
        border-radius: 6px;
        padding: 7px 12px;
        color: #e0e6f0;
        font-size: 13px;
    }
    QComboBox:focus {
        border: 1px solid #00d4aa;
    }
    QComboBox QAbstractItemView {
        background-color: #141929;
        selection-background-color: #1e3a5f;
        color: #e0e6f0;
        border: 1px solid #2a3550;
    }
    QPushButton {
        background-color: #00d4aa;
        color: #0a0e1a;
        border: none;
        border-radius: 6px;
        padding: 8px 18px;
        font-weight: bold;
        font-size: 13px;
    }
    QPushButton:hover {
        background-color: #00f0c0;
    }
    QPushButton:pressed {
        background-color: #009980;
    }
    QPushButton#danger {
        background-color: #e05555;
        color: white;
    }
    QPushButton#danger:hover {
        background-color: #ff6666;
    }
    QTableWidget {
        background-color: #0f1626;
        border: 1px solid #1e2d48;
        border-radius: 8px;
        gridline-color: #1e2d48;
        color: #e0e6f0;
        font-size: 13px;
    }
    QTableWidget::item {
        padding: 8px;
        border-bottom: 1px solid #1a2640;
    }
    QTableWidget::item:selected {
        background-color: #1e3a5f;
    }
    QHeaderView::section {
        background-color: #141929;
        color: #7eb8f7;
        font-weight: bold;
        padding: 8px;
        border: none;
        border-bottom: 2px solid #00d4aa;
        font-size: 12px;
    }
    QFrame#card {
        background-color: #111827;
        border: 1px solid #1e2d48;
        border-radius: 10px;
        padding: 10px;
    }
    QStatusBar {
        background-color: #0f1626;
        color: #7eb8f7;
        font-size: 12px;
    }
    """