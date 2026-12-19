from http.server import HTTPServer, SimpleHTTPRequestHandler
from livereload import Server
from jinja2 import Environment, FileSystemLoader, select_autoescape
from more_itertools import chunked
import json
import os
def on_reload():
    with open("books.json", "r",encoding='utf8') as my_file:
        books = json.load(my_file)
    env = Environment(
        loader=FileSystemLoader('.'),
        autoescape=select_autoescape(['html', 'xml'])
    )

    template = env.get_template('template.html')
    os.makedirs('pages', exist_ok=True)
    books_on_page = 20
    books_pages = list(chunked(books, books_on_page))
    total_pages = len(books_pages)
    for number,book_page in enumerate(books_pages, start=1):
        rendered_page = template.render(
            books=book_page,
            total_pages=total_pages,
            current_page=number
    
    )

        with open(f'./pages/index{number}.html', 'w', encoding="utf8") as file:
            file.write(rendered_page)
on_reload()
server = Server()
server.watch('template.html', on_reload)
server.serve(root='.', default_filename="./pages/index1.html")