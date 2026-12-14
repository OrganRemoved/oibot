from datetime import datetime
from functools import cached_property
from typing import ClassVar, Literal

from oibot.event import Event, EventType


class GroupBotRecvScopeChangeEvent(Event):
    event_type: ClassVar[EventType] = EventType.GROUP_BOT_RECV_SCOPE_CHANGE

    timestamp: datetime
    group_openid: str
    bot_openid: str
    op_member_openid: str
    recv_msg_setting: Literal["all", "only_mention", "mention_and_context"]
    previous_recv_msg_setting: Literal["all", "only_mention", "mention_and_context"]

    @cached_property
    def timestamp(self) -> datetime:
        return datetime.fromtimestamp(self.ctx["d"]["timestamp"])
