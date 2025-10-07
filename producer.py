#!/usr/bin/env python
# coding=utf-8
import pika

# Создаем credentials с логином и паролем
credentials = pika.PlainCredentials('admin', 'password123')

# Указываем credentials при подключении
connection = pika.BlockingConnection(
    pika.ConnectionParameters(
        host='172.18.0.2',  # Ваш IP адрес
        credentials=credentials
    )
)

channel = connection.channel()
channel.queue_declare(queue='hello')
channel.basic_publish(exchange='', routing_key='hello', body='Hello Netology!')
print(" [x] Sent 'Hello Netology!'")
connection.close()