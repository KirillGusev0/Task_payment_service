# shemas/payments.py
from decimal import Decimal
from pydantic import BaseModel

from domain.enums import (
    PaymentType,
    PaymentStatus,
    OrderPaymentStatus,
)


class PaymentCreateRequest(BaseModel):

    order_id: int
    amount: Decimal
    payment_type: PaymentType


class RefundRequest(BaseModel):

    payment_id: int


class PaymentResponse(BaseModel):

    id: int
    order_id: int
    amount: Decimal
    payment_type: PaymentType
    status: PaymentStatus

    class Config:

        from_attributes = True


class OrderResponse(BaseModel):

    id: int
    total_amount: Decimal
    payment_status: OrderPaymentStatus

    class Config:

        from_attributes = True
