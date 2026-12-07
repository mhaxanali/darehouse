# bot/logger.py
from datetime import datetime
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s - %(message)s"
)

class Colors:
    RESET = "\033[0m"
    GREEN = "\033[32m"
    CYAN = "\033[36m"
    YELLOW = "\033[33m"
    RED = "\033[31m"
    BOLD_RED = "\033[1;31m"
    MAGENTA = "\033[35m"
    BLUE = "\033[34m"
    GRAY = "\033[90m"


class Logger:
    def _timestamp(self) -> str:
        return datetime.now().strftime("%H:%M:%S")

    def generate_message(self, tag: str, color: str, message: str) -> str:
        ts = f"{Colors.GRAY}[{self._timestamp()}]{Colors.RESET}"
        tag_fmt = f"{color}[{tag}]{Colors.RESET}"
        return f"{ts} {tag_fmt} {message}"

    def bot_start(self, user: str, guild_count: int):
        logging.info(self.generate_message("STARTUP", Colors.GREEN, f"Logged in as {user} | {guild_count} guilds"))

    def cog_load(self, name: str, success: bool = True, error: str = None):
        if success:
            logging.info(self.generate_message("COG", Colors.CYAN, f"Loaded: {name}"))
        else:
            logging.warning(self.generate_message("COG", Colors.RED, f"Failed: {name} -> {error}"))

    def command(self, user: str, command_name: str, guild: str = "DM"):
        logging.info(self.generate_message("COMMAND", Colors.MAGENTA, f"{user} ran '{command_name}' in {guild}"))

    def error(self, message: str):
        logging.error(self.generate_message("ERROR", Colors.BOLD_RED, message))

    def warning(self, message: str):
        logging.warning(self.generate_message("WARN", Colors.YELLOW, message))

    def info(self, message: str):
        logging.info(self.generate_message("INFO", Colors.BLUE, message))
