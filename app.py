from flask import Flask, jsonify, request, render_template, send_from_directory, redirect, url_for
import dados

biblioteca = dados.carregar_do_arquivo()

app = Flask(__name__)

def deletar_livro(isbn):
    for l in biblioteca:
        if l['isbn'] == isbn:
            biblioteca.remove(l)
            dados.salvar_no_arquivo(biblioteca)
            return True
    return False

@app.route('/', methods=['GET'])
def interface_web():
    biblioteca = dados.carregar_do_arquivo()
    return render_template('biblioteca.html',biblioteca=biblioteca)

@app.route('/biblioteca/criar', methods=['GET', 'POST'])
def cria_livro():
    if request.method == 'POST':
        novo_livro = {
                    'isbn': request.form.get('isbn'),
                    'titulo': request.form.get('titulo'),
                    'autor': request.form.get('autor'),
                    "genero": request.form.get('genero'),
                    "ano_publicacao": request.form.get('ano_publicacao'),
                    "editora": request.form.get('editora'),
                    "paginas": request.form.get('paginas'),
                    "status": request.form.get('status'),
                    "localizacao": request.form.get('localizacao')
                }
        for l in biblioteca:
            if l['isbn'] == novo_livro['isbn']:
                return jsonify("Livro já está cadastrado"), 200
        biblioteca.append(novo_livro)
        dados.salvar_no_arquivo(biblioteca)
        return redirect(interface_web)
    else:
        return render_template('criar_livro.html')

@app.route('/biblioteca/atualizar', methods = ['GET', 'POST'])

def atualzar_livro():
    if request.method == 'GET':
         isbn = request.args.get('GET')
         print(isbn)

    for livro in biblioteca:
        if livro ['isbn'] == isbn:
            return render_template('alterar_livro.html', livro=livro)
        
    
    for livro in biblioteca:
        isbn = request.form.get('isbn')
        if livro['isbn'] == isbn:
            livro['título'] == request.form.get('título')
            livro['autor'] == request.form.get('autor')
            livro['genero'] == request.form.get('genero')
            livro['ano_publicado'] == request.form.get('ano_publicado')
            livro['editora'] == request.form.get('editora')
            livro['paginas'] == request.form.get('paginas')
            livro['status'] == request.form.get('status')
            livro['localizacao'] == request.form.get('localizacao')

            dados.salvar_no_arquivo(biblioteca)
        return "Livro não encontrado", 404
    
if __name__ == '__main__':
    app.run(debug=True)