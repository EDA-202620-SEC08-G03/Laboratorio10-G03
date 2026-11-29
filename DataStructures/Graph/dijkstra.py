from DataStructures.Map import map_linear_probing as mp
from DataStructures.Stack import stack
from DataStructures.List import array_list as al

from DataStructures.Graph import digraph as g
from DataStructures.Graph import edge as e

from DataStructures.Priority_queue import priority_queue as pq


def dijkstra(graph, source):

    search = {
        "source": source,
        "dist_to": mp.new_map(g.order(graph), 0.5),
        "edge_to": mp.new_map(g.order(graph), 0.5),
        "visited": mp.new_map(g.order(graph), 0.5),
        "pq": pq.new_heap(True)
    }

    mp.put(search["dist_to"], source, 0)
    pq.insert(search["pq"], 0, source)

    while not pq.is_empty(search["pq"]):

        actual = pq.delMin(search["pq"])
        
        if not mp.contains(search["visited"], actual):
            
            mp.put(search["visited"], actual, True)
            relax(search, graph, actual)

    return search


def relax(search, graph, vertex):

    distancia_actual = mp.get(search["dist_to"], vertex)

    arcos = g.edges_vertex(graph, vertex)

    for i in range(al.size(arcos)):

        arco = al.get_element(arcos, i)
        destino = e.to(arco)

        peso = e.weight(arco)
        distancia_nueva = distancia_actual + peso

        distancia_vieja = mp.get(search["dist_to"], destino)

        if distancia_vieja is None or distancia_nueva < distancia_vieja:

            mp.put(search["dist_to"], destino, distancia_nueva)
            mp.put(search["edge_to"], destino, vertex)
            pq.insert(search["pq"], distancia_nueva, destino)


def dist_to(search, vertex):

    return mp.get(search["dist_to"], vertex)


def has_path_to(search, vertex):

    return mp.contains(search["dist_to"], vertex)


def path_to(search, vertex):

    if not has_path_to(search, vertex):
        return None

    path = stack.new_stack()

    actual = vertex

    while actual != search["source"]:

        stack.push(path, actual)
        actual = mp.get(search["edge_to"], actual)

    stack.push(path, search["source"])

    return path