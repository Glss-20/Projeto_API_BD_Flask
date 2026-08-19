from flask import Flask, render_template, request, redirect, url_for, jsonify
import sqlite3
import database_com

app = Flask(__name__)

@app.route('/')
def home():

    conexao = sqlite3.connect("banco.db")
    comandos = conexao.cursor()
    comandos.execute(""" 
    SELECT * FROM tabela_tarefas """)
    tarefas = comandos.fetchall()
    conexao.close()

    return render_template('index.html', tarefas_banco=tarefas) #tarefas_banco é a variável do código python dentro do HTML


@app.route('/tarefas', methods=['GET','POST'])
def tarefas():

    if request.method == 'POST': # POST

        dados = request.json
        titulo = dados['titulo']
        descricao = dados['descricao']
        data_entrega = dados['data_entrega']
        resultado = database_com.criar_tarefa(titulo, descricao, data_entrega)
        return resultado

    if request.method == 'GET': # GET

        resultado = database_com.listar_tarefas()
        return resultado


@app.route('/tarefas/<int:id>', methods=['GET','PUT','DELETE'])
def tarefas_id(id):

    if request.method == 'GET': # GET (id)

        resultado = database_com.listar_tarefa_id(id)
        return resultado

    if request.method == 'PUT': # PUT

        dados = request.json
        titulo = dados['titulo']
        descricao = dados['descricao']
        data_entrega = dados['data_entrega']
        resultado = database_com.atualizar_tarefa(titulo, descricao, data_entrega, id)
        return resultado

    if request.method == 'DELETE': # DELETE

        resultado = database_com.deletar_tarefa(id)
        return resultado


if __name__ == '__main__':
    app.run(debug=True)