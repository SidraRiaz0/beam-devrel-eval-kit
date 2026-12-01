from library import Client

client = Client(token='demo')
print(client.get_book(42).title)
