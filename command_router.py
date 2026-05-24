"""
command_router.py — Glues the Brain's action output to command handlers.
"""

from commands import get_handler
from utils.logger import get_logger
from utils.text_helpers import ParsedAction

log = get_logger(__name__)


class CommandRouter:
    """
    Routes a ParsedAction to the registered command handler.

    Returns a human-readable result string suitable for TTS.
    """

    # Signals that require special handling in main.py
    SIGNAL_STOP = "__STOP__"
    SIGNAL_CLEAR_MEMORY = "__CLEAR_MEMORY__"

    def dispatch(self, action: ParsedAction) -> str:
        """
        Execute the command named in *action*.
        Returns the handler's result string, or an error message.
        """
        handler = get_handler(action.command)
        if handler is None:
            log.warning("Unknown command: '%s'", action.command)
            return f"I don't know how to execute the command '{action.command}' yet."

        try:
            log.info("Dispatching command '%s' with param '%s'",
                     action.command, action.param)
            result: str = handler(action.param)
            return result
        except Exception as exc:
            log.error(
                "Command '%s' raised an exception: %s",
                action.command, exc, exc_info=True
            )
            return f"Something went wrong while running '{action.command}'."
