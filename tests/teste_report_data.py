from models.report_data import ReportSummary


def main() -> None:
    resumo = ReportSummary(
        period_label="2026-11",
        total_records=3,
        total_amount=450.0,
        average_amount=150.0,
        by_category={"Consultoria": 300.0, "Suporte": 150.0},
    )

    assert resumo.period_label == "2026-11"
    assert resumo.total_records == 3
    assert resumo.total_amount == 450.0
    assert resumo.average_amount == 150.0
    assert resumo.by_category["Consultoria"] == 300.0

    try:
        ReportSummary(
            period_label="",
            total_records=1,
            total_amount=10.0,
            average_amount=10.0,
        )
        raise AssertionError("Deveria falhar com period_label vazio.")
    except ValueError:
        pass

    print("Teste de ReportSummary passou.")


if __name__ == "__main__":
    main()