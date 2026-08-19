# from flask import Flask, render_template, request, redirect, url_for, jsonify
# import sqlite3

# app = Flask(__name__)

# @app.route('/')
# def home():

#     conexao = sqlite3.connect("banco.db")
#     comandos = conexao.cursor()
#     comandos.execute(""" 
#     SELECT * FROM tabela_tarefas """)
#     tarefas = comandos.fetchall()
#     conexao.close()

#     return render_template('index.html', tarefas_banco=tarefas) #tarefas_banco é a variável do código python dentro do HTML

# @app.route('/sobre')
# def sobre():
#     return "Pagina sobre"


# @app.route('/adicionar', methods=['POST'])
# def adicionar():
#     titulo = request.form['titulo']
#     descricao = request.form['descricao']
#     data_entrega = request.form['data_entrega']

#     conexao = sqlite3.connect("banco.db")
#     comandos = conexao.cursor()
#     comandos.execute(""" 
#     INSERT INTO tabela_tarefas (titulo, descricao, data_entrega) VALUES(?,?,?)
#     """, (titulo, descricao, data_entrega))
#     conexao.commit()
#     conexao.close()

#     return redirect(url_for('home'))

# @app.route('/deletar', methods=['POST'])
# def deletar():
#     id = request.form['id']

#     conexao = sqlite3.connect("banco.db")
#     comandos = conexao.cursor()
#     comandos.execute(""" 
#     DELETE FROM tabela_tarefas WHERE id = ?   
#     """, (id,))
#     conexao.commit()
#     conexao.close()

#     return redirect(url_for('home'))

# @app.route('/editar/<int:id>')
# def editar(id):

#     conexao = sqlite3.connect("banco.db")
#     comandos = conexao.cursor()
#     comandos.execute(""" 
#     SELECT * FROM tabela_tarefas WHERE id = ?   
#     """, (id,))
#     tarefa_selecionada = comandos.fetchone()
#     conexao.close()

#     return render_template('editar.html', tarefa=tarefa_selecionada) #tarefas_banco é a variável do código python dentro do HTML


# @app.route('/atualizar', methods=["POST"])
# def atualizar():
#     id = request.form["id"]
#     titulo = request.form["titulo"]
#     descricao = request.form["descricao"]
#     data_entrega = request.form["data_entrega"]

#     conexao = sqlite3.connect("banco.db")
#     comandos = conexao.cursor()
#     comandos.execute("""
#     UPDATE tabela_tarefas SET titulo = ?, descricao = ?, data_entrega = ? WHERE id = ? 
#     """, (titulo, descricao, data_entrega, id))

#     conexao.commit()
#     conexao.close()
#     return redirect(url_for('home'))


# @app.route("/api/tarefas")
# def api_funcao():

#     conexao = sqlite3.connect("banco.db")
#     comandos = conexao.cursor()
#     comandos.execute(""" 
#     SELECT * FROM tabela_tarefas 
#     """)
#     tarefas_do_banco = comandos.fetchall()
#     lista_json = []
#     for tarefa in tarefas_do_banco:
#         dict_tarefa = {"id": tarefa[0], "titulo": tarefa[1], "descricao": tarefa[2], "data_entrega": tarefa[3]}
#         lista_json.append(dict_tarefa)

#     conexao.close()

#     return jsonify(lista_json)

    

# if __name__ == '__main__':
#     app.run(debug=True)