import logging
from enum import StrEnum
from typing import TYPE_CHECKING, Any, ClassVar, Literal, TypedDict

if TYPE_CHECKING:
    from oibot.bot import OiBot


class EventType(StrEnum):
    AT_MESSAGE_CREATE = "AT_MESSAGE_CREATE"
    AUDIO_FINISH = "AUDIO_FINISH"
    AUDIO_OR_LIVE_CHANNEL_MEMBER_ENTER = "AUDIO_OR_LIVE_CHANNEL_MEMBER_ENTER"
    AUDIO_OR_LIVE_CHANNEL_MEMBER_EXIT = "AUDIO_OR_LIVE_CHANNEL_MEMBER_EXIT"
    AUDIO_OFF_MIC = "AUDIO_OFF_MIC"
    AUDIO_ON_MIC = "AUDIO_ON_MIC"
    AUDIO_START = "AUDIO_START"
    C2C_MESSAGE_CREATE = "C2C_MESSAGE_CREATE"
    C2C_MSG_RECEIVE = "C2C_MSG_RECEIVE"
    C2C_MSG_REJECT = "C2C_MSG_REJECT"
    CHANNEL_CREATE = "CHANNEL_CREATE"
    CHANNEL_DELETE = "CHANNEL_DELETE"
    CHANNEL_UPDATE = "CHANNEL_UPDATE"
    DIRECT_MESSAGE_CREATE = "DIRECT_MESSAGE_CREATE"
    DIRECT_MESSAGE_DELETE = "DIRECT_MESSAGE_DELETE"
    FORUM_POST_CREATE = "FORUM_POST_CREATE"
    FORUM_POST_DELETE = "FORUM_POST_DELETE"
    FORUM_PUBLISH_AUDIT_RESULT = "FORUM_PUBLISH_AUDIT_RESULT"
    FORUM_REPLY_CREATE = "FORUM_REPLY_CREATE"
    FORUM_REPLY_DELETE = "FORUM_REPLY_DELETE"
    FORUM_THREAD_CREATE = "FORUM_THREAD_CREATE"
    FORUM_THREAD_DELETE = "FORUM_THREAD_DELETE"
    FORUM_THREAD_UPDATE = "FORUM_THREAD_UPDATE"
    FRIEND_ADD = "FRIEND_ADD"
    FRIEND_DEL = "FRIEND_DEL"
    GROUP_ADD_ROBOT = "GROUP_ADD_ROBOT"
    GROUP_AT_MESSAGE_CREATE = "GROUP_AT_MESSAGE_CREATE"
    GROUP_BOT_PERMISSION_CHANGE = "GROUP_BOT_PERMISSION_CHANGE"
    GROUP_BOT_PROACTIVE_MSG_CHANGE = "GROUP_BOT_PROACTIVE_MSG_CHANGE"
    GROUP_BOT_RECV_SCOPE_CHANGE = "GROUP_BOT_RECV_SCOPE_CHANGE"
    GROUP_DEL_ROBOT = "GROUP_DEL_ROBOT"
    GROUP_JOIN_REQUEST = "GROUP_JOIN_REQUEST"
    GROUP_MEMBER_ADD = "GROUP_MEMBER_ADD"
    GROUP_MEMBER_REMOVE = "GROUP_MEMBER_REMOVE"
    GROUP_MEMBER_ROLE_CHANGE = "GROUP_MEMBER_ROLE_CHANGE"
    GROUP_MESSAGE_CREATE = "GROUP_MESSAGE_CREATE"
    GROUP_MSG_RECEIVE = "GROUP_MSG_RECEIVE"
    GROUP_MSG_REJECT = "GROUP_MSG_REJECT"
    GUILD_CREATE = "GUILD_CREATE"
    GUILD_DELETE = "GUILD_DELETE"
    GUILD_MEMBER_ADD = "GUILD_MEMBER_ADD"
    GUILD_MEMBER_REMOVE = "GUILD_MEMBER_REMOVE"
    GUILD_MEMBER_UPDATE = "GUILD_MEMBER_UPDATE"
    GUILD_UPDATE = "GUILD_UPDATE"
    INTERACTION_CREATE = "INTERACTION_CREATE"
    MESSAGE_AUDIT_PASS = "MESSAGE_AUDIT_PASS"
    MESSAGE_AUDIT_REJECT = "MESSAGE_AUDIT_REJECT"
    MESSAGE_CREATE = "MESSAGE_CREATE"
    MESSAGE_DELETE = "MESSAGE_DELETE"
    MESSAGE_REACTION_ADD = "MESSAGE_REACTION_ADD"
    MESSAGE_REACTION_REMOVE = "MESSAGE_REACTION_REMOVE"
    OPEN_FORUM_POST_CREATE = "OPEN_FORUM_POST_CREATE"
    OPEN_FORUM_POST_DELETE = "OPEN_FORUM_POST_DELETE"
    OPEN_FORUM_REPLY_CREATE = "OPEN_FORUM_REPLY_CREATE"
    OPEN_FORUM_REPLY_DELETE = "OPEN_FORUM_REPLY_DELETE"
    OPEN_FORUM_THREAD_CREATE = "OPEN_FORUM_THREAD_CREATE"
    OPEN_FORUM_THREAD_DELETE = "OPEN_FORUM_THREAD_DELETE"
    OPEN_FORUM_THREAD_UPDATE = "OPEN_FORUM_THREAD_UPDATE"
    PUBLIC_MESSAGE_DELETE = "PUBLIC_MESSAGE_DELETE"


class Context(TypedDict):
    d: dict[str, Any]
    id: str
    op: int
    s: int
    t: str


class Event:
    event_type: ClassVar[EventType]

    events: ClassVar[dict[str, type[Event]]] = {}

    d: dict[str, Any]
    id: str
    op: int
    s: int
    t: str

    def __new__(cls, bot: OiBot, ctx: Context) -> Event:
        return (
            event.__new__(event, bot, ctx)
            if (event := cls.dispatch(ctx)) is not cls
            else super().__new__(cls)
        )

    def __init__(self, bot: OiBot, ctx: Context) -> None:
        self.bot = bot
        self.ctx = ctx

        logging.info(self)

    def __init_subclass__(cls, *args: Any, **kwargs: Any) -> None:
        super().__init_subclass__(*args, **kwargs)

        logging.debug(f"registered {cls} as type {cls.event_type}")

        Event.events.setdefault(cls.event_type, cls)

    def __getattr__(self, name: str) -> Any:
        try:
            return self.ctx["d"][name]

        except KeyError:
            raise AttributeError(
                f"{type(self).__name__!r} object has no attribute {name!r}"
            ) from None

    def __getitem__(self, name: Literal["d", "id", "op", "s", "t"]) -> Any:
        return self.ctx[name]

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}({', '.join(f'{k}={v}' for k, v in self.ctx.items())})"

    @classmethod
    def dispatch(cls, ctx: Context) -> type[Event]:
        return cls.events.get(ctx["t"], cls)
