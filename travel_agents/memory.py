
"""
Very lightweight profile memory.

In production you would persist this in Redis / Postgres, keyed by user_id.
For demo we just store one 'current user profile' dict in memory.
"""

from typing import Dict, Any

_user_profile_state: Dict[str, Any] = {}


def update_user_profile(preferences: Dict[str, Any]) -> Dict[str, Any]:
    """Merge new preferences into in-memory profile."""
    global _user_profile_state
    _user_profile_state.update({k: v for k, v in preferences.items() if v is not None})
    return _user_profile_state.copy()


def get_user_profile() -> Dict[str, Any]:
    """Return a snapshot of the current profile."""
    return _user_profile_state.copy()
