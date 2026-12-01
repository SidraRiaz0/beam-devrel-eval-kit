import urllib.request, json
req = urllib.request.Request('https://api.fictional-library.example/loans',
    data=json.dumps({'book_id': 42, 'member_id': 7}).encode())
print(urllib.request.urlopen(req).read())
