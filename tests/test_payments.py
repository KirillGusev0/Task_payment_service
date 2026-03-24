from infrastructure.models import OrderModel


def create_order(session):

    order = OrderModel(total_amount=100)

    session.add(order)

    session.flush()

    return order


def test_cash_payment(client, session):

    order = create_order(session)

    response = client.post(
        "/payments",
        json={
            "order_id": order.id,
            "amount": 50,
            "payment_type": "cash",
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "completed"


def test_partial_payment_status(client, session):

    order = create_order(session)

    client.post(
        "/payments",
        json={
            "order_id": order.id,
            "amount": 40,
            "payment_type": "cash",
        },
    )

    session.refresh(order)

    assert order.payment_status == "partially_paid"


def test_overpayment_forbidden(client, session):

    order = create_order(session)

    client.post(
        "/payments",
        json={
            "order_id": order.id,
            "amount": 80,
            "payment_type": "cash",
        },
    )

    response = client.post(
        "/payments",
        json={
            "order_id": order.id,
            "amount": 50,
            "payment_type": "cash",
        },
    )

    assert response.status_code == 400


def test_refund(client, session):

    order = create_order(session)

    payment = client.post(
        "/payments",
        json={
            "order_id": order.id,
            "amount": 100,
            "payment_type": "cash",
        },
    ).json()

    response = client.post(f"/payments/{payment['id']}/refund")

    assert response.status_code == 200

    assert response.json()["status"] == "refunded"
