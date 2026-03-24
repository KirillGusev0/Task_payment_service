from fastapi import Request
from fastapi.responses import JSONResponse

from domain.exceptions import (
    PaymentAmountExceeded,
    PaymentNotFound,
)


def register_exception_handlers(app):

    @app.exception_handler(PaymentAmountExceeded)
    async def amount_exceeded_handler(
        request: Request,
        exc: PaymentAmountExceeded,
    ):

        return JSONResponse(
            status_code=400,
            content={"detail": "payment exceeds order amount"},
        )

    @app.exception_handler(PaymentNotFound)
    async def payment_not_found_handler(
        request: Request,
        exc: PaymentNotFound,
    ):

        return JSONResponse(
            status_code=404,
            content={"detail": "payment not found"},
        )
