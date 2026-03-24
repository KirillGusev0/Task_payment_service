from decimal import Decimal
from typing import List

from domain.enums import OrderPaymentStatus, PaymentStatus


class Order:

    def __init__(
        self,
        id: int,
        total_amount: Decimal,
        payment_status: OrderPaymentStatus,
        payments: List["Payment"] | None = None,
    ):
        self.id = id
        self.total_amount = total_amount
        self.payment_status = payment_status
        self.payments = payments or []

    def paid_amount(self) -> Decimal:
        return sum(
            p.amount for p in self.payments if p.status == PaymentStatus.COMPLETED
        )

    def refundable_amount(self) -> Decimal:
        return sum(
            p.amount for p in self.payments if p.status == PaymentStatus.COMPLETED
        )

    def update_status(self):

        paid = self.paid_amount()

        if paid == 0:
            self.payment_status = OrderPaymentStatus.NOT_PAID

        elif paid < self.total_amount:
            self.payment_status = OrderPaymentStatus.PARTIALLY_PAID

        else:
            self.payment_status = OrderPaymentStatus.PAID


class Payment:

    def __init__(
        self,
        id: int,
        order_id: int,
        amount: Decimal,
        status: PaymentStatus,
        payment_type: str,
    ):
        self.id = id
        self.order_id = order_id
        self.amount = amount
        self.status = status
        self.payment_type = payment_type

    def mark_completed(self):
        self.status = PaymentStatus.COMPLETED

    def mark_refunded(self):
        self.status = PaymentStatus.REFUNDED
