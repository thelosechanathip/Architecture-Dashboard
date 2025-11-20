from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QGridLayout
from app.components.cards import StatCard
from app.components.charts import ChartWidget

class DashboardPage(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        
        title = QLabel("Overview Dashboard")
        title.setObjectName("PageTitle")
        layout.addWidget(title)
        
        # Grid of Cards
        stats_layout = QGridLayout()
        stats_layout.addWidget(StatCard("Revenue", "$120k", "💰"), 0, 0)
        stats_layout.addWidget(StatCard("Users", "1,204", "👤"), 0, 1)
        stats_layout.addWidget(StatCard("Projects", "42", "🚀"), 0, 2)
        stats_layout.addWidget(StatCard("Tasks", "15", "⏳"), 0, 3)
        layout.addLayout(stats_layout)
        
        layout.addSpacing(20)
        
        # Chart
        layout.addWidget(ChartWidget())
        
        layout.addStretch()
        self.setLayout(layout)