import logging
import google.cloud.logging
import traceback
import sys
from app.core.config import settings


class CloudLogger:
    def __init__(self):
        if settings.ENV in ["production", "staging"]:
            self.client = google.cloud.logging.Client()
            self.handler = self.client.get_default_handler()
            logging.getLogger().setLevel(logging.DEBUG)
            logging.getLogger().addHandler(self.handler)
        else:
            logging.basicConfig(stream=sys.stdout, level=logging.DEBUG)

    # ログを出力する関数
    def log(self, level, *args, **kwargs):
        message = "\n".join(str(arg) for arg in args)
        # 環境変数が本番環境かステージング環境の場合はログを出力
        if settings.ENV in ["production", "staging"]:
            # ログレベルに応じてログを出力
            if level == "debug":
                logging.debug(message)
            elif level == "info":
                logging.info(message)
            elif level == "warning":
                logging.warning(message)
            elif level == "error":
                logging.error(message)
            elif level == "critical":
                logging.critical(message)
            else:
                raise ValueError("Invalid log level.")
        # それ以外の場合は標準出力に出力
        else:
            print(message)

    # 例外をログに出力する関数
    def log_exception(self, e):
        exception_type = type(e).__name__
        message = str(e) or "(no message)"
        trace = traceback.format_exc()
        if settings.ENV in ["production", "staging"]:
            logging.error(
                f"Exception: {exception_type}: {message}\nTraceback:\n{trace}"
            )
        else:
            print(f"Exception: {exception_type}: {message}\nTraceback:\n{trace}")
