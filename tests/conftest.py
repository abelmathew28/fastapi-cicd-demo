from datetime import datetime

import pytest

from app.api.routers import items


@pytest.fixture(autouse=True)
def reset_items() -> None:
    items._ITEMS[:] = [items.Item(id=1, name="sample", created_at=datetime.utcnow())]
