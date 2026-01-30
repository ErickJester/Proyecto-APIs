from flask import Flask 
from flask import request
from flask import Request
from flask import jsonify

# Crear la primer app en Flask 
app = Flask (__name__)

@app.route("/")
def holaMundo():
    return "Hola Mundo"

tasks = []

#Este endpoint solo acepta peticion GET
@app.get("/tasks")
def leerTask():
    
    categoriaSeleccionada = request.args.get("categoria")
    
    if categoriaSeleccionada == None:
        return jsonify({
            "tasks": tasks
        }), 200
    
    categoriaSeleccionada = int(categoriaSeleccionada)
    
    if categoriaSeleccionada not in [1, 2, 3]:
        return jsonify ({
            "respuesta" : "Valor erroneo"
        }), 400
        
    taskFiltrada = []
    for task in tasks: 
        if task["categoria"] == categoriaSeleccionada:
            taskFiltrada.append(task)
        
    return jsonify({
            "tasks": taskFiltrada
        }), 202
   
    

#Este endpoint solo acepta peticion POST
@app.post("/tasks")
def crearTask():
    
    global idUnico
    respuesta : Request = request
    json_respuesta = request.json
    
    # Validar siempre los datos 
    if 'titulo' not in json_respuesta or 'descripcion' not in json_respuesta or 'categoria' not in json_respuesta:
        return jsonify ({
            "respuesta" : "No encontrado"
        }), 400
        
    titulo = json_respuesta["titulo"]
    descripcion = json_respuesta["descripcion"]
    categoria = json_respuesta["categoria"]
    
    if categoria not in [1, 2, 3]:
        return jsonify ({
            "respuesta" : "Valor erroneo"
        }), 400
        
    
    print(titulo, descripcion, categoria)
    
    if titulo == "" or descripcion == "" or categoria == "":
        return jsonify ({
            "respuesta" : "No debe haber campos vacios "
        }), 400
    
    tasks.append({
        "descripcion": descripcion,
        "titulo": titulo,
        "id": idUnico,
        "categoria": categoria
    })
    
    idUnicoParaRespuesta = idUnico
    idUnico += 1
    
    return jsonify ({
            "respuesta" : "Elemento Creado",
            "id": idUnicoParaRespuesta
        }), 201

@app.delete("/tasks")
def borrarTasks():
    idPorBorrar = request.args.get("id")
    categoriaPorBorrar = request.args.get("categoria")
    if idPorBorrar == None and categoriaPorBorrar == None:
        tasks.clear()
        return jsonify ({
            "respuesta" : "Todos los elementos eliminados"
        }), 202
    if idPorBorrar:
        idPorBorrar = int(idPorBorrar)
    if categoriaPorBorrar:
        categoriaPorBorrar = int(categoriaPorBorrar)
   
        
    estaEncontrado = False
    indiceTask = 0
    numEliminados = 0
    if categoriaPorBorrar:
        if categoriaPorBorrar in [1, 2, 3]:
            while indiceTask < len(tasks):
                if tasks[indiceTask]["categoria"] == categoriaPorBorrar:
                    tasks.pop(indiceTask)
                    numEliminados += 1
                else: 
                    indiceTask += 1
                        
            if numEliminados == 0:
                return jsonify ({
                            "respuesta" : "Ningun elemento eliminado"
                        }), 200
            else:         
                return jsonify ({
                        "respuesta" : "Elementos eliminados"
                    }), 200
                
        return jsonify ({
                    "respuesta" : "Categoria Erronea"
                }), 400
    else:             
        indiceTask = 0
        for task in tasks:
            if task["id"] == idPorBorrar:
                estaEncontrado = True
                break
            indiceTask += 1
        
        if estaEncontrado == True:
            tasks.pop(indiceTask)
            return jsonify ({
                "respuesta" : "Elemento eliminado"
            }), 200
            
        return jsonify ({
                "respuesta" : "id no encontrado"
            }), 404 

    
    
    
# Para borrar se necesitan id para saber que actualizar
@app.patch("/tasks")
def actualizarTask():
    
    json_respuesta = request.json
    idPorActualizar = request.args.get("id")
    
    if idPorActualizar == None:
        return jsonify ({
            "respuesta" : "id no esta llegando"
        }), 400
    idPorActualizar=int(idPorActualizar)
    camposEncontrados = False      
       
    for campo in ['titulo', 'descripcion', 'categoria']:
        if campo in json_respuesta:
            camposEncontrados = True
    if not camposEncontrados:
        return jsonify ({
                "respuesta" : "Numero de campos no valido"
            }), 400
    '''
    titulo = json_respuesta['titulo']
    descripcion = json_respuesta['descripcion']
    categoria = json_respuesta['categoria']
    
    camposVacios = False
    if titulo == "":
        camposVacios = True
    if descripcion == "":
        camposVacios = True
    if categoria == "":
        camposVacios = True

    if camposVacios:
        return jsonify({
            "respuesta": "No debe haber campos vacios "
        }), 400
        
    '''
    if 'categoria' in json_respuesta:
        if json_respuesta["categoria"] not in [1, 2, 3]:
            return jsonify ({
                "respuesta" : "categoria erronea"
            }), 400
     
       
    estaEncontrado = False
    indiceTask = 0
    # Buscar el id en task
    for task in tasks:
        
        if task["id"] == idPorActualizar:
            estaEncontrado = True
            break
        
        indiceTask += 1
        
    if estaEncontrado == True:
        task = tasks[indiceTask]
        if 'titulo' in json_respuesta and 'descripcion' in json_respuesta and 'categoria' in json_respuesta:
            task["titulo"] = json_respuesta["titulo"]
            task["descripcion"] = json_respuesta["descripcion"]
            task["categoria"] = json_respuesta["categoria"]
        elif 'categoria' in json_respuesta and ('titulo' not in json_respuesta and 'descripcion' not in json_respuesta):
            task["categoria"] = json_respuesta["categoria"]
        else:
            return jsonify ({
                "respuesta" : "Entrada invalida"
            }), 404 
        
        return jsonify ({
            "respuesta" : "Actividad actualizada "
        }), 200
   
    return jsonify ({
            "respuesta" : "id no encontrado"
        }), 400
        
idUnico = 0
app.run(debug=True) 