from dataclasses import dataclass
from pathlib import Path
import os

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    input_csv_path: Path
    output_dir: Path
    smtp_host: str
    smtp_port: int
    smtp_username: str
    smtp_password: str
    email_from: str
    email_to: str

    def __post_init__(self) -> None:
        if not str(self.input_csv_path).strip():
            raise ValueError("INPUT_CSV_PATH não pode ser vazio.")
        if not str(self.output_dir).strip():
            raise ValueError("OUTPUT_DIR não pode ser vazio.")
        if not self.smtp_host.strip():
            raise ValueError("SMTP_HOST não pode ser vazio.")
        if self.smtp_port <= 0 or self.smtp_port > 65535:
            raise ValueError("SMTP_PORT deve estar entre 1 e 65535.")
        if not self.smtp_username.strip():
            raise ValueError("SMTP_USERNAME não pode ser vazio.")
        if not self.smtp_password.strip():
            raise ValueError("SMTP_PASSWORD não pode ser vazia.")
        if not self.email_from.strip():
            raise ValueError("EMAIL_FROM não pode ser vazio.")
        if not self.email_to.strip():
            raise ValueError("EMAIL_TO não pode ser vazio.")

    @classmethod
    def from_env(cls, env_path: Path | str | None = None) -> "Settings":
        if env_path is not None:
            load_dotenv(dotenv_path=env_path, override=False)
        else:
            load_dotenv(override=False)

        raw_port = os.getenv("SMTP_PORT", "").strip()
        try:
            smtp_port = int(raw_port)
        except ValueError as exc:
            raise ValueError("SMTP_PORT deve ser um número inteiro válido.") from exc

        return cls(
            input_csv_path=Path(os.getenv("INPUT_CSV_PATH", "").strip()),
            output_dir=Path(os.getenv("OUTPUT_DIR", "").strip()),
            smtp_host=os.getenv("SMTP_HOST", "").strip(),
            smtp_port=smtp_port,
            smtp_username=os.getenv("SMTP_USERNAME", "").strip(),
            smtp_password=os.getenv("SMTP_PASSWORD", "").strip(),
            email_from=os.getenv("EMAIL_FROM", "").strip(),
            email_to=os.getenv("EMAIL_TO", "").strip(),
        )