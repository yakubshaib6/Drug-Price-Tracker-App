# models.py
from dataclasses import dataclass
from datetime import datetime

@dataclass
class Drug:
    name: str
    price: float
    # Remove pharmacy: str
    # Remove location: str
    date_added: str = None

    def __post_init__(self):
        if self.date_added is None:
            self.date_added = datetime.now().strftime("%Y-%m-%d")