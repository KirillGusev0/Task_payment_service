# services/payment_service.py
from decimal import Decimal

from sqlalchemy.orm import Session

from domain.enums import (
    PaymentStatus,
    OrderPaymentStatus,
    PaymentType,
)

from domain.exceptions import (
    PaymentAmountExceeded,
    PaymentNotFound,
)

from infrastructure.models import (
    OrderModel,
    PaymentModel,
)


class PaymentService:

    def __init__(self, session: Session):

        self.session = session

    def create_payment(
        self,
        order: OrderModel,
        amount: Decimal,
        payment_type: PaymentType,
    ) -> PaymentModel:

        self._validate_amount(order, amount)

        payment = PaymentModel(
            order_id=order.id,
            amount=amount,
            payment_type=payment_type,
            status=PaymentStatus.PENDING,
        )

        order.payments.append(payment)

        self.session.flush()

        return payment

    def deposit(
        self,
        order: OrderModel,
        payment: PaymentModel,
    ):

        payment.status = PaymentStatus.COMPLETED

        self._update_order_status(order)

    def refund(
        self,
        order: OrderModel,
        payment: PaymentModel,
    ):

        if payment.status != PaymentStatus.COMPLETED:
            raise PaymentNotFound()

        payment.status = PaymentStatus.REFUNDED

        self._update_order_status(order)

    def _validate_amount(
        self,
        order: OrderModel,
        new_amount: Decimal,
    ):

        paid_amount = sum(
            p.amount for p in order.payments if p.status == PaymentStatus.COMPLETED
        )

        if paid_amount + new_amount > order.total_amount:
            raise PaymentAmountExceeded()

    def _update_order_status(
        self,
        order: OrderModel,
    ):

        paid_amount = sum(
            p.amount for p in order.payments if p.status == PaymentStatus.COMPLETED
        )

        if paid_amount == 0:

            order.payment_status = OrderPaymentStatus.NOT_PAID

        elif paid_amount < order.total_amount:

            order.payment_status = OrderPaymentStatus.PARTIALLY_PAID

        else:

            order.payment_status = OrderPaymentStatus.PAID

    def mark_failed(
        self,
        payment: PaymentModel,
    ):

        payment.status = PaymentStatus.FAILED
