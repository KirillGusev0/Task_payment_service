# Task_payment_service
payments_service

Сервис для работы с платежами по заказам с поддержкой частичной оплаты, возвратов и интеграции с API банка (эквайринг).

Возможности:

создание платежей для заказа  
поддержка нескольких платежей на один заказ  
частичная оплата заказа  
возврат платежей  
автоматическое обновление статуса заказа  
интеграция с внешним API банка  
синхронизация статуса платежа с банком  
валидация входных данных  
PostgreSQL хранение данных  
Alembic миграции  
unit тесты (pytest)  
docker запуск  

---

Основные компоненты:

payment service:

создание платежа  
контроль суммы оплат  
изменение статуса заказа  
поддержка нескольких типов платежей  
операции deposit и refund  

bank integration:

запрос на создание платежа в банке  
хранение bank_payment_id  
проверка статуса платежа  
синхронизация статусов  

REST API:

создание платежа  
возврат платежа  
получение статуса платежа  

database:

PostgreSQL  
миграции Alembic  

---

Локальный запуск:
```bach
git clone https://github.com/KirillGusev0/Task_payment_service.git

cd payments_service

python3 -m venv venv

# Linux / macOS
source venv/bin/activate

# Windows
venv\Scripts\activate

pip install --upgrade pip
pip install -r requirements.txt
```
создать БД:
```bach
createdb payments
createdb payments_test
```
применить миграции:
```bach
alembic upgrade head
```
запуск сервиса:
```bach
uvicorn app.main:app --reload --port 8005
```
после чего перейти:
```bach
http://127.0.0.1:8005/docs
```

запуск через Docker:
```bach
docker-compose up --build

после запуска сервис доступен:

http://127.0.0.1:8005/docs
```
ТЗ:
