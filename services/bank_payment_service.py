# services/bank_payment_service.py
from decimal import Decimal

from sqlalchemy.orm import Session

from domain.enums import (
    PaymentStatus,
    PaymentType,
)

from domain.bank_enums import BankPaymentStatus

from infrastructure.models import (
    OrderModel,
    PaymentModel,
)

from integrations.bank_client import BankClient

from services.payment_service import PaymentService


class BankPaymentService:

    def __init__(
        self,
        session: Session,
        bank_client: BankClient,
    ):

        self.session = session

        self.bank_client = bank_client

        self.payment_service = PaymentService(session)

    def create_acquiring_payment(
        self,
        order: OrderModel,
        amount: Decimal,
    ) -> PaymentModel:

        payment = self.payment_service.create_payment(
            order,
            amount,
            PaymentType.ACQUIRING,
        )

        bank_payment_id = self.bank_client.acquiring_start(
            order_id=order.id,
            amount=float(amount),
        )

        payment.bank_payment_id = bank_payment_id

        self.session.flush()

        return payment

    def sync_payment_status(
        self,
        payment: PaymentModel,
        order: OrderModel,
    ) -> PaymentModel:

        if not payment.bank_payment_id:

            return payment

        bank_payment = self.bank_client.acquiring_check(
            payment.bank_payment_id,
        )

        if bank_payment.status == BankPaymentStatus.SUCCESS:

            if payment.status != PaymentStatus.COMPLETED:

                self.payment_service.deposit(
                    order,
                    payment,
                )

        elif bank_payment.status == BankPaymentStatus.FAILED:

            payment.status = PaymentStatus.FAILED

        return payment
