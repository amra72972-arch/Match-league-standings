import sys
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QTableWidget, QTableWidgetItem,
    QComboBox, QSpinBox, QFrame, QStatusBar, QHeaderView, QMessageBox
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
import database
import theme

class FootballTracker(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("⚽ Football League Tracker")
        self.setMinimumSize(900, 680)
        database.init_db()
        self.init_ui()

    def init_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QVBoxLayout(central)
        main_layout.setSpacing(12)
        main_layout.setContentsMargins(20, 15, 20, 15)

        title = QLabel("⚽ Football League Tracker")
        title.setObjectName("title")
        title.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(title)

        top_layout = QHBoxLayout()
        top_layout.setSpacing(15)

        team_card = QFrame()
        team_card.setObjectName("card")
        team_layout = QVBoxLayout(team_card)
        team_layout.setSpacing(8)

        team_label = QLabel("Add New Team")
        team_label.setObjectName("section")
        team_layout.addWidget(team_label)

        self.team_input = QLineEdit()
        self.team_input.setPlaceholderText("e.g. Manchester United")
        team_layout.addWidget(self.team_input)

        add_team_btn = QPushButton("+ Add Team")
        add_team_btn.clicked.connect(self.add_team)
        team_layout.addWidget(add_team_btn)

        top_layout.addWidget(team_card)

        match_card = QFrame()
        match_card.setObjectName("card")
        match_layout = QVBoxLayout(match_card)
        match_layout.setSpacing(8)

        match_label = QLabel("Record Match Result")
        match_label.setObjectName("section")
        match_layout.addWidget(match_label)

        home_layout = QHBoxLayout()
        self.home_combo = QComboBox()
        self.home_combo.setMinimumWidth(150)
        self.home_goals = QSpinBox()
        self.home_goals.setRange(0, 20)
        self.home_goals.setFixedWidth(60)
        home_layout.addWidget(QLabel("Home:"))
        home_layout.addWidget(self.home_combo)
        home_layout.addWidget(self.home_goals)
        match_layout.addLayout(home_layout)

        away_layout = QHBoxLayout()
        self.away_combo = QComboBox()
        self.away_combo.setMinimumWidth(150)
        self.away_goals = QSpinBox()
        self.away_goals.setRange(0, 20)
        self.away_goals.setFixedWidth(60)
        away_layout.addWidget(QLabel("Away:"))
        away_layout.addWidget(self.away_combo)
        away_layout.addWidget(self.away_goals)
        match_layout.addLayout(away_layout)

        add_match_btn = QPushButton("⚽ Add Result")
        add_match_btn.clicked.connect(self.add_match)
        match_layout.addWidget(add_match_btn)

        top_layout.addWidget(match_card, 2)
        main_layout.addLayout(top_layout)

        standings_label = QLabel("🏆 League Standings")
        standings_label.setObjectName("section")
        main_layout.addWidget(standings_label)

        self.table = QTableWidget()
        headers = ["#", "Team", "P", "W", "D", "L", "GF", "GA", "GD", "PTS"]
        self.table.setColumnCount(len(headers))
        self.table.setHorizontalHeaderLabels(headers)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        self.table.verticalHeader().setVisible(False)
        self.table.setAlternatingRowColors(True)
        main_layout.addWidget(self.table)

        delete_layout = QHBoxLayout()
        delete_layout.addStretch()
        del_btn = QPushButton("🗑 Delete Selected Team")
        del_btn.setObjectName("danger")
        del_btn.clicked.connect(self.delete_team)
        delete_layout.addWidget(del_btn)
        main_layout.addLayout(delete_layout)

        self.status = QStatusBar()
        self.setStatusBar(self.status)
        self.status.showMessage("Ready — Football League Tracker")

        self.update_standings()
        self.update_combos()

    def add_team(self):
        name = self.team_input.text().strip()
        if not name:
            self.status.showMessage("⚠ Please enter a team name!")
            return
        if database.add_team(name):
            self.team_input.clear()
            self.status.showMessage(f"✅ Team '{name}' added successfully!")
            self.update_standings()
            self.update_combos()
        else:
            self.status.showMessage(f"⚠ Team '{name}' already exists!")

    def add_match(self):
        home_idx = self.home_combo.currentIndex()
        away_idx = self.away_combo.currentIndex()
        if home_idx < 0 or away_idx < 0:
            self.status.showMessage("⚠ Please select both teams!")
            return
        home_id = self.home_combo.currentData()
        away_id = self.away_combo.currentData()
        if home_id == away_id:
            self.status.showMessage("⚠ Home and Away teams must be different!")
            return
        home_goals = self.home_goals.value()
        away_goals = self.away_goals.value()
        database.add_match_result(home_id, away_id, home_goals, away_goals)
        self.home_goals.setValue(0)
        self.away_goals.setValue(0)
        home_name = self.home_combo.currentText()
        away_name = self.away_combo.currentText()
        self.status.showMessage(f"✅ Result: {home_name} {home_goals} - {away_goals} {away_name}")
        self.update_standings()

    def delete_team(self):
        row = self.table.currentRow()
        if row < 0:
            self.status.showMessage("⚠ Please select a team to delete!")
            return
        team_id = self.table.item(row, 0).data(Qt.UserRole)
        team_name = self.table.item(row, 1).text()
        reply = QMessageBox.question(self, "Confirm Delete",
            f"Delete team '{team_name}'?",
            QMessageBox.Yes | QMessageBox.No)
        if reply == QMessageBox.Yes:
            database.delete_team(team_id)
            self.status.showMessage(f"🗑 Team '{team_name}' deleted.")
            self.update_standings()
            self.update_combos()

    def update_combos(self):
        teams = database.get_all_teams()
        self.home_combo.clear()
        self.away_combo.clear()
        for tid, name in teams:
            self.home_combo.addItem(name, tid)
            self.away_combo.addItem(name, tid)

    def update_standings(self):
        standings = database.get_standings()
        self.table.setRowCount(len(standings))
        for row, team in enumerate(standings):
            tid, name, played, wins, draws, losses, gf, ga, gd, pts = team
            pos_item = QTableWidgetItem(str(row + 1))
            pos_item.setData(Qt.UserRole, tid)
            pos_item.setTextAlignment(Qt.AlignCenter)
            self.table.setItem(row, 0, pos_item)
            self.table.setItem(row, 1, QTableWidgetItem(name))
            for col, val in enumerate([played, wins, draws, losses, gf, ga, gd, pts], start=2):
                item = QTableWidgetItem(str(val))
                item.setTextAlignment(Qt.AlignCenter)
                if col == 9:
                    item.setFont(QFont("Segoe UI", 13, QFont.Bold))
                self.table.setItem(row, col, item)

        colors = ["#b8860b", "#a8a8a8", "#cd7f32"]
        for i in range(min(3, self.table.rowCount())):
            for col in range(self.table.columnCount()):
                item = self.table.item(i, col)
                if item:
                    from PyQt5.QtGui import QColor
                    item.setBackground(QColor(colors[i]).lighter(30))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet(theme.get_dark_theme())
    window = FootballTracker()
    window.show()
    sys.exit(app.exec_())