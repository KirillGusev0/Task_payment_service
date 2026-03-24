from enum import Enum


class BankPaymentStatus(str, Enum):

    CREATED = "created"
    PROCESSING = "processing"
    SUCCESS = "success"
    FAILED = "failed"
