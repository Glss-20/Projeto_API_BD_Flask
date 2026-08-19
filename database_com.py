from flask import jsonify
import sqlite3

def criar_tarefa(titulo,descricao, data_entrega): # POST
    conexao = sqlite3.connect("banco.db")
    comandos = conexao.cursor()
    comandos.execute(""" 
    INSERT INTO tabela_tarefas (titulo, descricao, data_entrega) VALUES(?,?,?)
    """, (titulo, descricao, data_entrega))
    conexao.commit()
    conexao.close()
    return jsonify({"mensagem": "Adicionado com Sucesso"})


def listar_tarefas(): # GET
    conexao = sqlite3.connect("banco.db")
    comandos = conexao.cursor()
    comandos.execute(""" 
    SELECT * FROM tabela_tarefas 
    """)
    tarefas_do_banco = comandos.fetchall()
    lista_json = []
    for tarefa in tarefas_do_banco:
        dict_tarefa = {"id": tarefa[0], "titulo": tarefa[1], "descricao": tarefa[2], "data_entrega": tarefa[3]}
        lista_json.append(dict_tarefa)

    conexao.close()
    return jsonify(lista_json)


def listar_tarefa_id(id): # GET (id)
    conexao = sqlite3.connect("banco.db")
    comandos = conexao.cursor()
    comandos.execute(""" 
    SELECT * FROM tabela_tarefas WHERE id = ?
    """, (id,))
    tarefa_selecionada = comandos.fetchone()
    dict_tarefa = {"id": tarefa_selecionada[0], "titulo": tarefa_selecionada[1], "descricao": tarefa_selecionada[2], "data_entrega": tarefa_selecionada[3]}
    tarefa_json = dict_tarefa

    conexao.close()
    return jsonify(tarefa_json)    


def atualizar_tarefa(titulo, descricao, data_entrega, id): # PUT
    conexao = sqlite3.connect("banco.db")
    comandos = conexao.cursor()
    comandos.execute("""
    UPDATE tabela_tarefas SET titulo = ?, descricao = ?, data_entrega = ? WHERE id = ? 
    """, (titulo, descricao, data_entrega, id,))

    conexao.commit()
    conexao.close()

    return jsonify({"Mensagem" : "Atualizado com Sucesso"})


def deletar_tarefa(id): # DELETE
    conexao = sqlite3.connect("banco.db")
    comandos = conexao.cursor()
    comandos.execute(""" 
    DELETE FROM tabela_tarefas WHERE id = ?   
    """, (id,))
    conexao.commit()
    conexao.close()

    return jsonify({"Mensagem" : "Deletado com Sucesso"})