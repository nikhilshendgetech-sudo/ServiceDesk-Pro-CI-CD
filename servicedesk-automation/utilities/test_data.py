from uuid import uuid4

from utilities.config import DEFAULT_CATEGORY, DEFAULT_PRIORITY, TEST_DESCRIPTION


def unique_title(prefix: str) -> str:
    """Return a unique ticket title so tests remain isolated across runs."""
    return f"{prefix} - {uuid4().hex[:8]}"


def ticket_data(
    prefix: str,
    category: str = DEFAULT_CATEGORY,
    priority: str = DEFAULT_PRIORITY,
) -> dict[str, str]:
    """Build consistent test ticket data without repeating test values."""
    return {
        "title": unique_title(prefix),
        "description": TEST_DESCRIPTION,
        "category": category,
        "priority": priority,
    }
