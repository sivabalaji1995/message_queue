# 🐇 RabbitMQ Producer–Consumer Example (Python)

This project demonstrates a simple Producer–Consumer architecture using Python and RabbitMQ. The producer sends a message to a queue, and the consumer listens to that queue and processes the message asynchronously.

---

## 📌 Architecture Overview

Producer → RabbitMQ (Queue: `orders`) → Consumer

- `producer.py` publishes a message to the `orders` queue.
- RabbitMQ acts as the message broker.
- `consumer.py` listens and processes incoming messages.

---

## 📂 Project Structure

.
├── producer.py  
├── consumer.py  
└── README.md  

---

## 🛠 Prerequisites

- Python 3.x  
- Docker  
- pip  

Install dependency:

pip install pika

---

## 🐳 Run RabbitMQ Using Docker

Start RabbitMQ with management plugin enabled:

docker run -d \
  --hostname rabbitmq \
  --name rabbitmq \
  -p 5672:5672 \
  -p 15672:15672 \
  rabbitmq:3-management

### Port Details

- 5672 → Messaging port used by applications  
- 15672 → RabbitMQ Management UI  

---

## 🌐 Access RabbitMQ Management UI

Open in browser:

http://localhost:15672

Default credentials:

- Username: guest  
- Password: guest  

You can monitor queues, messages, connections, and consumers from the dashboard.

---

## 🚀 Running the Application

### Step 1: Start the Consumer

python consumer.py

Expected output:

Waiting for messages...

The consumer now listens continuously for messages from the `orders` queue.

---

### Step 2: Run the Producer

python producer.py

Producer output:

[x] Sent: Order Created

Consumer output:

[x] Received: Order Created

---

## 🔎 Code Explanation

### producer.py

- Connects to RabbitMQ
- Declares the `orders` queue (creates if not exists)
- Publishes a message
- Closes the connection

Message publishing logic:

channel.basic_publish(
    exchange='',
    routing_key='orders',
    body=message
)

- `exchange=''` uses the default exchange
- `routing_key='orders'` specifies the queue name

---

### consumer.py

- Connects to RabbitMQ
- Declares the same queue
- Registers a callback function
- Starts consuming messages

Message consumption logic:

channel.basic_consume(
    queue='orders',
    on_message_callback=callback,
    auto_ack=True
)

- `auto_ack=True` automatically acknowledges message receipt

---

## ⚙️ How It Works Internally

1. Producer sends message to RabbitMQ.
2. RabbitMQ stores the message in the `orders` queue.
3. Consumer retrieves the message.
4. Message is acknowledged.
5. RabbitMQ removes the message from the queue.

This demonstrates asynchronous communication and loose coupling between services.

---

## 📈 Real-World Use Cases

This pattern is widely used in:

- Order processing systems  
- Payment services  
- Email notification systems  
- Microservices communication  
- Event-driven architectures  

---

## 🔄 Possible Improvements

To make this production-ready:

- Use durable queues:

  channel.queue_declare(queue='orders', durable=True)

- Enable message persistence  
- Use manual acknowledgments (`auto_ack=False`)  
- Add retry mechanisms  
- Add structured logging  
- Use environment variables for configuration  

---

## 🧠 Learning Outcome

This project helps you understand:

- Message queues  
- Producer–Consumer pattern  
- Event-driven architecture  
- Asynchronous system design  
- Loose coupling between services  

---

## 📜 License

This project is intended for learning and demonstration purposes.