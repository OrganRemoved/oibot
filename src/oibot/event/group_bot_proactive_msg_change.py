from datetime import datetime
from functools import cached_property
from typing import ClassVar

from oibot.event import Event, EventType


class GroupBotProactiveMsgChangeEvent(Event):
    event_type: ClassVar[EventType] = EventType.GROUP_BOT_PROACTIVE_MSG_CHANGE

    timestamp: datetime
    group_openid: str
    bot_openid: str
    op_member_openid: str
    allow_proactive_msg: bool
    previous_allow_proactive_msg: bool

    @cached_property
    def timestamp(self) -> datetime:
        return datetime.fromtimestamp(self.ctx["d"]["timestamp"])
