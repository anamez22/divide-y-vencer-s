
import csv

def leerProductos(archivo):
    productos = []
    with open(archivo, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for fila in reader:
            producto = {
                'id': int(fila['id']),
                'nombre': fila['nombre'],
                'precio': float(fila['precio']),
                'calificacion': int(fila['calificacion']),
                'stock': int(fila['stock'])
            }
            productos.append(producto)
    return productos

def mergeSort(productos):
    if len(productos) <= 1:
        return productos
    
    mid = len(productos) // 2
    izquierda = productos[:mid]
    derecha = productos[mid:]
    
    izquierda_ordenada = mergeSort(izquierda)
    derecha_ordenada = mergeSort(derecha)
    
    return merge(izquierda_ordenada, derecha_ordenada)

def merge(izq, der):
    resultado = []
    i = j = 0
    
    while i < len(izq) and j < len(der):
# Ordenamiento por calificación 
        if (izq[i]['calificacion'] > der[j]['calificacion'] or 
            (izq[i]['calificacion'] == der[j]['calificacion'] and izq[i]['precio'] < der[j]['precio'])):
            resultado.append(izq[i])
            i += 1
        else:
            resultado.append(der[j])
            j += 1
    
    while i < len(izq):
        resultado.append(izq[i])
        i += 1
        
    while j < len(der):
        resultado.append(der[j])
        j += 1
    
    return resultado

if __name__ == "__main__":
    productos = leerProductos('productos.csv')
    productos_ordenados = mergeSort(productos)
    
# 10 mejores productos
    print("Los 10 mejores productos:")
    for i, producto in enumerate(productos_ordenados[:10], 1):
        print(f"{i}. {producto['nombre']} - Calificación: {producto['calificacion']} - Precio: ${producto['precio']}")