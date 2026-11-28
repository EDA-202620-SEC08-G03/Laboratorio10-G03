from DataStructures.List import array_list as al 
from DataStructures.Priority_queue import pq_entry as pqe


def default_compare_higher_value(father_node, child_node):
    if pqe.get_priority(father_node) >= pqe.get_priority(child_node):
        return True
    return False

def default_compare_lower_value(father_node, child_node):
    if pqe.get_priority(father_node) <= pqe.get_priority(child_node):
        return True
    return False

def new_heap (is_min_pq=True):
    
    elementos = al.new_list()
    al.add_last(elementos, None)
    
    if is_min_pq is True:
        comparacion = default_compare_lower_value
    else:
        comparacion = default_compare_higher_value
    
    my_heap = {
        'elements': elementos,
        'size': 0,
        'cmp_function': comparacion
    }
    
    return my_heap


def priority(my_heap, parent, child):
    return my_heap["cmp_function"](parent, child)

def exchange (my_heap, i, j):
    
    if i < 1 or j < 1 or i > my_heap["size"] or j > my_heap["size"]:
        return my_heap
    al.exchange(my_heap["elements"], i, j)
    return my_heap 

def swim (my_heap, pos):
    
    seguir = True
    while pos > 1 and seguir:
        papito = pos // 2
        papito_node = al.get_element(my_heap["elements"], papito)
        hijito_node = al.get_element(my_heap["elements"], pos)
        
        if priority(my_heap, papito_node, hijito_node):
            seguir = False
        else:
            exchange(my_heap, papito, pos)
            pos = papito
            
    return my_heap

def insert (my_heap, priority, value):
    
    nodo_nuevo = pqe.new_pq_entry(priority, value)
    al.add_last(my_heap["elements"], nodo_nuevo)
    my_heap["size"] += 1
    swim(my_heap, my_heap["size"])
    
    return my_heap


def size (my_heap):
    return my_heap["size"]

def is_empty (my_heap):
    return my_heap["size"] == 0


def sink (my_heap, pos):
    
    seguir = True
    while 2 * pos <= my_heap["size"] and seguir:
        hijo = 2 * pos
        
        if hijo < my_heap["size"]:
            petro = al.get_element(my_heap["elements"], hijo)
            uribe = al.get_element(my_heap["elements"], hijo + 1)
            if priority(my_heap, uribe, petro):
                hijo = hijo + 1
                
        nodo = al.get_element(my_heap["elements"], pos)
        nodo_hijo = al.get_element(my_heap["elements"], hijo)
        
        if priority(my_heap, nodo, nodo_hijo):
            seguir = False
        else:
            exchange(my_heap, pos, hijo)
            pos = hijo
            
    return my_heap

def remove (my_heap):
    
    if my_heap["size"] == 0:
        return None
    
    raiz = al.get_element(my_heap["elements"], 1)
    ultimo = al.get_element(my_heap["elements"], my_heap["size"])
    
    al.change_info(my_heap["elements"], 1, ultimo)
    
    al.remove_last(my_heap["elements"])
    my_heap["size"] -= 1
    
    sink(my_heap, 1)
    
    return pqe.get_value(raiz)


def get_first_priority (my_heap):
    
    if my_heap["size"] == 0:
        return None
    
    primero = al.get_element(my_heap["elements"], 1)
    return pqe.get_value(primero)


def is_present_value (my_heap, value):
    
    pos = 1
    encontrado = -1
    
    while pos <= my_heap["size"] and encontrado == -1:
        nodo = al.get_element(my_heap["elements"], pos)
        valornodo = pqe.get_value(nodo)
        if valornodo == value:
            encontrado = pos
        pos += 1
        
    return encontrado


def contains (my_heap, value):
    
    return is_present_value(my_heap, value) != -1


def improve_priority (my_heap, priority, value):
    
    pos = is_present_value(my_heap, value)
    if pos != -1:
        nodo = al.get_element(my_heap["elements"], pos)
        nodo_nuevo = pqe.new_pq_entry(priority, value)
        funcioncomp = my_heap["cmp_function"]
        if funcioncomp (nodo_nuevo, nodo) is True:
            pqe.set_priority(nodo, priority)
            swim(my_heap, pos)
            
    return my_heap
def min(my_heap):
    """
    Retorna el elemento de mayor prioridad
    (la raíz del heap) sin eliminarlo.
    """

    if my_heap["size"] == 0:
        return None

    root = al.get_element(my_heap["elements"], 1)
    return pqe.get_value(root)
def delMin(my_heap):
    """
    Elimina y retorna el elemento de mayor prioridad.
    """

    if my_heap["size"] == 0:
        return None

    root = al.get_element(my_heap["elements"], 1)
    last = al.get_element(my_heap["elements"], my_heap["size"])

    al.change_info(my_heap["elements"], 1, last)

    al.remove_last(my_heap["elements"])
    my_heap["size"] -= 1

    if my_heap["size"] > 0:
        sink(my_heap, 1)

    return pqe.get_value(root)