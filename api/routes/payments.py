from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.orm import Session

from infrastructure.db import get_session

from infrastructure.models import OrderModel, PaymentModel

from schemas.payment import PaymentCreateRequest, PaymentResponse

from services.payment_service import PaymentService
from services.bank_payment_service import BankPaymentService

from domain.enums import PaymentType
from integrations.bank_client import BankClient

router = APIRouter(prefix="/payments")


def get_payment_service(session: Session = Depends(get_session)) -> PaymentService:
    return PaymentService(session)


def get_bank_payment_service(
    session: Session = Depends(get_session),
    bank_client: BankClient = Depends(),
) -> BankPaymentService:
    return BankPaymentService(session, bank_client)


@router.post(
    "",
    response_model=PaymentResponse,
)
def create_payment(
    payload: PaymentCreateRequest,
    payment_service: PaymentService = Depends(get_payment_service),
    bank_service: BankPaymentService = Depends(get_bank_payment_service),
    session: Session = Depends(get_session),
):
    order = session.get(OrderModel, payload.order_id)
    if not order:
        raise HTTPException(status_code=404, detail="order not found")

    if payload.payment_type == PaymentType.CASH:
        payment = payment_service.create_payment(
            order,
            payload.amount,
            payload.payment_type,
        )
        payment_service.deposit(order, payment)
    else:
        payment = bank_service.create_acquiring_payment(order, payload.amount)

    session.commit()
    return PaymentResponse.from_orm(payment)


@router.post(
    "/{payment_id}/refund",
    response_model=PaymentResponse,
)
def refund_payment(
    payment_id: int,
    payment_service: PaymentService = Depends(get_payment_service),
    session: Session = Depends(get_session),
):
    payment = session.get(PaymentModel, payment_id)
    if not payment:
        raise HTTPException(status_code=404, detail="payment not found")

    order = payment.order
    payment_service.refund(order, payment)
    session.commit()
    return PaymentResponse.from_orm(payment)


@router.get(
    "/{payment_id}",
    response_model=PaymentResponse,
)
def get_payment(
    payment_id: int,
    bank_service: BankPaymentService = Depends(get_bank_payment_service),
    session: Session = Depends(get_session),
):
    payment = session.get(PaymentModel, payment_id)
    if not payment:
        raise HTTPException(status_code=404, detail="payment not found")

    if payment.payment_type == PaymentType.ACQUIRING:
        bank_service.sync_payment_status(payment, payment.order)
        session.commit()

    return PaymentResponse.from_orm(payment)
