from dataclasses import dataclass
from datetime import datetime


@dataclass
class DraftPost:
    id: int
    topic: str
    content: str
    status: str
    created_at: datetime
    updated_at: datetime
