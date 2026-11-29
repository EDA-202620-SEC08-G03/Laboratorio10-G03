from DataStructures.Map import map_linear_probing as mp
from DataStructures.Queue import queue
from DataStructures.Stack import stack
from DataStructures.List import array_list as al
from DataStructures.Graph import digraph as g


def bfs(graph, source):

    search = {
        "source": source,
        "visited": mp.new_map(g.order(graph), 0.5),
        "edge_to": mp.new_map(g.order(graph), 0.5)
    }

    bfs_vertex(search, graph, source)

    return search


def bfs_vertex(search, graph, source):

    q = queue.new_queue()

    mp.put(search["visited"], source, True)

    queue.enqueue(q, source)

    while not queue.is_empty(q):

        actual = queue.dequeue(q)
        adyacentes = g.adjacents(graph, actual)

        for i in range(al.size(adyacentes)):
            
            adyacente = al.get_element(adyacentes, i)
            if not mp.contains(search["visited"], adyacente):

                mp.put(search["visited"], adyacente, True)
                mp.put(search["edge_to"], adyacente, actual)
                queue.enqueue(q, adyacente)


def has_path_to(search, vertex):

    return mp.contains(search["visited"], vertex)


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