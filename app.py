from flask import Flask, render_template, request
from flask_bootstrap import Bootstrap4

app = Flask(__name__)
bootstrap = Bootstrap4(app)

livros = []
id_counter = 1

@app.route('/')
def index():
    return render_template('index.html', livros=livros)

@app.route('/add', methods=['POST'])
def adicionar_livro():
    global id_counter
    titulo = request.form['titulo']
    autor = request.form['autor']
    genero = request.form.get('genero', '')
    ano = request.form.get('ano_publicacao', '')

    livro = {
        'id': id_counter,
        'titulo': titulo,
        'autor': autor,
        'genero': genero,
        'ano_publicacao': ano
    }
    livros.append(livro)
    id_counter += 1
    return render_template('index.html', livros=livros)

@app.route('/delete/<int:id>')
def deletar_livro(id):
    global livros
    livros = [livro for livro in livros if livro['id'] != id]
    return render_template('index.html', livros=livros)

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def editar_livro(id):
    livro = next((livro for livro in livros if livro['id'] == id), None)
    if not livro:
        return "Livro não encontrado", 404

    if request.method == 'POST':
        livro['titulo'] = request.form['titulo']
        livro['autor'] = request.form['autor']
        livro['genero'] = request.form.get('genero', '')
        livro['ano_publicacao'] = request.form.get('ano_publicacao', '')
        return render_template('index.html', livros=livros)

    return render_template('edit.html', livro=livro)
