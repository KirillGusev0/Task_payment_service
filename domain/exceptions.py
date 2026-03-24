class DomainError(Exception):
    pass


class PaymentAmountExceeded(DomainError):
    pass


class PaymentNotFound(DomainError):
    pass


class InvalidRefundAmount(DomainError):
    pass


class OrderAlreadyPaid(DomainError):
    pass
