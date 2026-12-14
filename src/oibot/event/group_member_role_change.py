from dataclasses import dataclass
from datetime import datetime
from functools import cached_property
from typing import ClassVar, Literal

from oibot.event import Event, EventType


class GroupMemberRoleChangeEvent(Event):
    @dataclass(frozen=True, slots=True)
    class BotPermissionItem:
        permission: Literal["remove_member", "recall_others_message", "at_all_members"]
        group_authorized: bool

    event_type: ClassVar[EventType] = EventType.GROUP_MEMBER_ROLE_CHANGE

    timestamp: datetime
    group_openid: str
    member_openid: str
    op_member_openid: str
    member_role: Literal["member", "owner", "admin"]
    previous_member_role: Literal["member", "owner", "admin"]
    admin_permissions: list[BotPermissionItem]

    @cached_property
    def admin_permissions(self) -> list[BotPermissionItem]:
        return [
            self.BotPermissionItem(
                permission=item["permission"],
                group_authorized=item["group_authorized"],
            )
            for item in self.ctx["d"].get("admin_permissions") or []
        ]

    @cached_property
    def timestamp(self) -> datetime:
        return datetime.fromtimestamp(self.ctx["d"]["timestamp"])
