from fastapi import Depends

from sqlalchemy.orm import Session

from infrastructure.db import get_session

from integrations.bank_client import BankClient

from services.payment_service import PaymentService

from services.bank_payment_service import (
    BankPaymentService,
)


def get_payment_service(
    session: Session = Depends(get_session),
):

    return PaymentService(session)


def get_bank_payment_service(
    session: Session = Depends(get_session),
):

    return BankPaymentService(
        session=session,
        bank_client=BankClient(),
    )
