async function getBook() {
  const res = fetch('https://api.fictional-library.example/books/42');
  return res.json();
}
