def handle(event):
    return HANDLERS[event['type']](event)
