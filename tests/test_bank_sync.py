from unittest.mock import patch, MagicMock

from infrastructure.models import OrderModel


def create_order(session):

    order = OrderModel(total_amount=100)

    session.add(order)

    session.flush()

    return order


@patch("integrations.bank_client.BankClient.acquiring_start")
def test_acquiring_payment(
    mock_start,
    client,
    session,
):

    mock_start.return_value = "bank123"

    order = create_order(session)

    response = client.post(
        "/payments",
        json={
            "order_id": order.id,
            "amount": 100,
            "payment_type": "acquiring",
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "pending"


@patch("api.routes.payments.BankClient.acquiring_start")
@patch("api.routes.payments.BankClient.acquiring_check")
def test_bank_sync_success(mock_check, mock_start, client, session):

    mock_start.return_value = "bank123"

    mock_check.return_value = MagicMock(
        status="success", amount=100, bank_payment_id="bank123", paid_at=None
    )

    order = create_order(session)

    payment = client.post(
        "/payments",
        json={
            "order_id": order.id,
            "amount": 100,
            "payment_type": "acquiring",
        },
    ).json()

    response = client.get(f"/payments/{payment['id']}")

    assert response.json()["status"] == "completed"
