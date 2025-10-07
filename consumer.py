#!/usr/bin/env python
# coding=utf-8
import pika

# Создаем credentials с логином и паролем
credentials = pika.PlainCredentials('admin', 'password123')

# Указываем credentials при подключении
connection = pika.BlockingConnection(
    pika.ConnectionParameters(
        host='localhost',  # Используем localhost
        credentials=credentials
    )
)

channel = connection.channel()
channel.queue_declare(queue='hello')

def callback(ch, method, properties, body):
    print(" [x] Received %r" % body)

# Исправленный вызов basic_consume
channel.basic_consume(
    queue='hello',
    on_message_callback=callback,
    auto_ack=True
)

print(' [*] Waiting for messages. To exit press CTRL+C')
channel.start_consuming()