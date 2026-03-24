import requests

from dataclasses import dataclass
from datetime import datetime

from domain.bank_enums import BankPaymentStatus


class BankAPIError(Exception):
    pass


class BankConnectionError(BankAPIError):
    pass


class BankPaymentNotFound(BankAPIError):
    pass


@dataclass
class BankPayment:

    bank_payment_id: str
    amount: float
    status: BankPaymentStatus
    paid_at: datetime | None


class BankClient:

    BASE_URL = "https://bank.api"

    TIMEOUT = 5

    def acquiring_start(
        self,
        order_id: int,
        amount: float,
    ) -> str:

        try:

            response = requests.post(
                f"{self.BASE_URL}/acquiring_start",
                json={
                    "order_id": order_id,
                    "amount": amount,
                },
                timeout=self.TIMEOUT,
            )

        except requests.RequestException as exc:

            raise BankConnectionError() from exc

        data = response.json()

        if response.status_code != 200:

            raise BankAPIError(data)

        return data["bank_payment_id"]

    def acquiring_check(
        self,
        bank_payment_id: str,
    ) -> BankPayment:

        try:

            response = requests.get(
                f"{self.BASE_URL}/acquiring_check",
                params={
                    "bank_payment_id": bank_payment_id,
                },
                timeout=self.TIMEOUT,
            )

        except requests.RequestException as exc:

            raise BankConnectionError() from exc

        data = response.json()

        if response.status_code == 404:

            raise BankPaymentNotFound()

        if response.status_code != 200:

            raise BankAPIError(data)

        return BankPayment(
            bank_payment_id=data["bank_payment_id"],
            amount=data["amount"],
            status=BankPaymentStatus(data["status"]),
            paid_at=data.get("paid_at"),
        )
