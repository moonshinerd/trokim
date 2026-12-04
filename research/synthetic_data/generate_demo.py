"""Gera a biblioteca de demonstração com dados exclusivamente fictícios.

Na raiz do projeto: PYTHONPATH=api api/.venv/bin/python research/synthetic_data/generate_demo.py
"""

import random
from calendar import monthrange
from datetime import date
from pathlib import Path

from generate_document_images import SEED, original

from app.domain.models import Account, Statement, Transaction
from app.services.library_service import Library
from app.services.library_store import snapshot_from
from app.services.transfer_service import TransferService

OUTPUT = Path(__file__).with_name("demo_snapshot.json")


def build() -> Library:
    conta, cartao = "demo:conta", "demo:cartao"
    library = Library(
        accounts={
            conta: Account(
                id=conta,
                acct_id="demo-conta",
                kind="conta",
                owner="pessoal",
                label="Conta de demonstração",
            ),
            cartao: Account(
                id=cartao,
                acct_id="demo-cartao",
                kind="cartao",
                owner="pessoal",
                label="Cartão de demonstração",
            ),
        },
    )

    def add(account: str, day: date, description: str, amount: float, **fields) -> Transaction:
        statement_id = f"{account}:{day:%Y-%m}"
        statement = library.statements[statement_id]
        tx = Transaction(
            id=f"demo-{len(library.transactions) + 1}",
            account_id=account,
            date=day,
            description=description,
            amount=abs(amount),
            type="credit" if amount > 0 else "debit",
            source_file=statement.filename,
            source_kind=statement.kind,
            statement_id=statement_id,
            **fields,
        )
        library.transactions.append(tx)
        statement.imported_count += 1
        return tx

    for installment, month in enumerate((9, 10, 11), start=1):
        for account in library.accounts.values():
            key = f"{account.id}:2026-{month:02}"
            last_day = date(2026, month, monthrange(2026, month)[1])
            library.statements[key] = Statement(
                id=key,
                account_id=account.id,
                filename=f"{account.acct_id}-2026-{month:02}.ofx",
                kind=account.kind,
                period_start=date(2026, month, 1),
                period_end=last_day,
                covered_until=last_day,
                status="fechada",
            )
        add(conta, date(2026, month, 5), "Salário fictício", 3800, category="renda")
        add(conta, date(2026, month, 7), "Aluguel fictício", -1150, category="moradia")
        add(
            cartao,
            date(2026, month, 9),
            "Mercado Sintético",
            -(300 + 25 * installment),
            category="alimentacao",
            nature="compra",
        )
        add(
            cartao,
            date(2026, month, 12),
            f"Bicicleta de exemplo {installment}/4",
            -95,
            category="transporte",
            nature="compra",
            merchant="Bicicleta de exemplo",
            installment_number=installment,
            installment_total=4,
        )
        add(
            cartao,
            date(2026, month, 18),
            "Cinema Sintético",
            -(25 + 5 * installment),
            category="lazer",
            nature="compra",
        )

    day = date(2026, 11, 20)
    debit = add(conta, day, "Transferência própria de exemplo", -220, nature="pix_enviado")
    credit = add(cartao, day, "Transferência própria de exemplo", 220, nature="pix_recebido")
    TransferService.confirm(library, debit.uid, credit.uid)

    # Usa o mesmo gabarito que produz o comprovante D01.png.
    receipt = original(1, random.Random(SEED))["fields"]
    library.transactions.append(
        Transaction(
            id="demo-comprovante",
            account_id=conta,
            date=date.fromisoformat(receipt["date"]),
            description=receipt["counterparty"],
            merchant=receipt["counterparty"],
            amount=float(receipt["amount"]),
            type="debit",
            nature="pix_enviado",
            origin="documento",
            source_file="comprovante-demonstracao.png",
        )
    )
    return library


if __name__ == "__main__":
    OUTPUT.write_text(snapshot_from(build()).model_dump_json(indent=2) + "\n", encoding="utf-8")
