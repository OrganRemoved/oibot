from dataclasses import dataclass
from datetime import datetime
from functools import cached_property
from typing import ClassVar, Literal

from oibot.event import Event, EventType


class GroupBotPermissionChangeEvent(Event):
    @dataclass(frozen=True, slots=True)
    class BotPermissionChangeItem:
        permission: Literal["remove_member", "recall_others_message", "at_all_members"]
        enabled: bool

    event_type: ClassVar[EventType] = EventType.GROUP_BOT_PERMISSION_CHANGE

    timestamp: datetime
    group_openid: str
    bot_openid: str
    op_member_openid: str
    changes: list[BotPermissionChangeItem]

    @cached_property
    def changes(self) -> list[BotPermissionChangeItem]:
        return [
            self.BotPermissionChangeItem(
                permission=change["permission"],
                enabled=change["enabled"],
            )
            for change in self.ctx["d"].get("changes", [])
        ]

    @cached_property
    def timestamp(self) -> datetime:
        return datetime.fromtimestamp(self.ctx["d"]["timestamp"])
