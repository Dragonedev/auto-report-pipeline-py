from dataclasses import dataclass, field


@dataclass(frozen=True)
class ReportSummary:
    period_label: str
    total_records: int
    total_amount: float
    average_amount: float
    by_category: dict[str, float] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.period_label.strip():
            raise ValueError("period_label não pode ser vazio.")
        if self.total_records < 0:
            raise ValueError("total_records não pode ser negativo.")
        if self.total_amount < 0:
            raise ValueError("total_amount não pode ser negativo.")
        if self.average_amount < 0:
            raise ValueError("average_amount não pode ser negativo.")