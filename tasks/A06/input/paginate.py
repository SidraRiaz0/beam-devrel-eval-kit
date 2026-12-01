token = 'first'
while token:
    page, token = fetch_page(token)
    print(page)
