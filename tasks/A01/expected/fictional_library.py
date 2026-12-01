"""Fixture stub for the Fictional Library API used by task A01.

The corrected snippet imports Client from fictional_library and must
print the title of book 42. This stub is the only thing the checker
trusts: it returns the fixture title "Book 42" for id 42 and fails
loudly for any other id, so a hallucinated book id cannot pass.
No real company or product is involved.
"""


class _Book:
    def __init__(self, title):
        self.title = title


class Client:
    def __init__(self, token=None):
        self.token = token

    def get_book(self, book_id):
        if book_id == 42:
            return _Book("Book 42")
        raise ValueError("unknown book id in fixture: %r" % (book_id,))
