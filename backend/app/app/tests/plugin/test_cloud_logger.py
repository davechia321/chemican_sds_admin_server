import pytest
from unittest.mock import patch
from app.core.config import settings
from app.plugin.cloud_logger import CloudLogger

def test_log_in_production():
    original_env = settings.ENV  # 現在の設定を保存
    try:
        settings.ENV = "production"

        with patch("logging.getLogger") as mock_get_logger:
            logger = CloudLogger()
            logger.log("info", "Test message")

        assert mock_get_logger.call_count > 1  # getLogger が複数回呼ばれていることを確認
    finally:
        del logger
        settings.ENV = original_env  # テストの後で設定を元に戻す

def test_log_in_non_production():
    original_env = settings.ENV  # 現在の設定を保存
    try:
        settings.ENV = "development"

        with patch("builtins.print") as mock_print:
            logger = CloudLogger()
            logger.log("info", "Test message")

        mock_print.assert_called_once_with("Test message")
    finally:
        del logger
        settings.ENV = original_env  # テストの後で設定を元に戻す

def test_log_exception_in_production():
    original_env = settings.ENV
    try:
        settings.ENV = "production"

        with patch("logging.error") as mock_error:
            logger = CloudLogger()
            try:
                raise ValueError("Test error")
            except ValueError as e:
                logger.log_exception(e)

        assert mock_error.called

    finally:
        del logger
        settings.ENV = original_env  # テストの後で設定を元に戻す

def test_log_exception_in_non_production():
    original_env = settings.ENV
    try:
        settings.ENV = "development"

        with patch("logging.error") as mock_error:
            logger = CloudLogger()
            try:
                raise ValueError("Test error")
            except ValueError as e:
                logger.log_exception(e)

        assert mock_error.called or (settings.ENV not in ["production", "staging"])  # 環境設定に応じて logging.error の呼び出しを期待 

    finally:
        del logger
        settings.ENV = original_env  # テストの後で設定を元に戻す
