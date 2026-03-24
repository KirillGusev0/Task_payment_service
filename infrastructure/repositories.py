from sqlalchemy.orm import Session

from infrastructure.models import OrderModel, PaymentModel


class OrderRepository:

    def __init__(self, session: Session):
        self.session = session

    def get(self, order_id: int) -> OrderModel | None:

        return self.session.get(OrderModel, order_id)

    def save(self, order: OrderModel):

        self.session.add(order)


class PaymentRepository:

    def __init__(self, session: Session):
        self.session = session

    def get(self, payment_id: int) -> PaymentModel | None:

        return self.session.get(PaymentModel, payment_id)

    def save(self, payment: PaymentModel):

        self.session.add(payment)
