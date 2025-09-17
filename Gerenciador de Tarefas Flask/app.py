"""Aplicação Flask simples de lista de tarefas (to-do).

Funcionalidades:
- Adicionar tarefas
- Marcar tarefas como concluídas
- Exibir tarefas (incompletas primeiro)
"""

from flask import Flask, request, redirect, render_template

app = Flask(__name__)

# Armazena as tarefas em memória durante a execução do servidor
# Cada tarefa: {"id": int, "texto": str, "feito": bool}
tarefas = []
# Contador incremental para gerar IDs únicos de tarefas
proximo_id = 1

def adicionar_tarefa(texto):
    """Cria e adiciona uma nova tarefa com o próximo ID disponível."""
    global proximo_id
    tarefas.append({'id': proximo_id, 'texto': texto, 'feito': False})
    proximo_id += 1

def completar_tarefa(tarefa_id):
    """Marca a tarefa com o ID informado como concluída (feito=True)."""
    for tarefa in tarefas:
        if tarefa['id'] == tarefa_id:
            tarefa['feito'] = True
            break

@app.route('/')
def index():
    # Endpoint principal: renderiza a página com a lista de tarefas
    # e classifica para mostrar primeiro as não concluídas.
    tarefas_classificadas = sorted(tarefas, key=lambda t: t['feito'])
    return render_template('index.html', tarefas=tarefas_classificadas)

@app.route('/adicionar', methods=['POST'])
def adicionar():
    # Recebe o texto do formulário e adiciona uma nova tarefa
    texto_tarefa = request.form.get('texto_tarefa')
    if texto_tarefa:
        adicionar_tarefa(texto_tarefa)
    return redirect('/')

@app.route('/completar/<int:id>')
def completar(id):
    # Marca a tarefa especificada como concluída e retorna à página inicial
    completar_tarefa(id)
    return redirect('/')

if __name__ == '__main__':
    # Executa o servidor Flask em modo de desenvolvimento
    app.run(debug=True)