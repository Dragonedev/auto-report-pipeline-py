import os
from pathlib import Path
from unittest.mock import patch

from config.settings import Settings


def main() -> None:
    env_vars = {
        "INPUT_CSV_PATH": "data/input.csv",
        "OUTPUT_DIR": "output",
        "SMTP_HOST": "smtp.example.com",
        "SMTP_PORT": "587",
        "SMTP_USERNAME": "user@example.com",
        "SMTP_PASSWORD": "secret",
        "EMAIL_FROM": "sender@example.com",
        "EMAIL_TO": "receiver@example.com",
    }

    with patch.dict(os.environ, env_vars, clear=False):
        settings = Settings.from_env(env_path=Path("non_existent.env"))
        assert settings.smtp_port == 587
        assert settings.smtp_host == "smtp.example.com"
        assert settings.output_dir == Path("output")

    bad_env = dict(env_vars, SMTP_PORT="abc")
    with patch.dict(os.environ, bad_env, clear=False):
        try:
            Settings.from_env(env_path=Path("non_existent.env"))
            raise AssertionError("Deveria falhar com SMTP_PORT inválido.")
        except ValueError:
            pass

    print("Teste de Settings passou.")


if __name__ == "__main__":
    main()