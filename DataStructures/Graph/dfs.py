from DataStructures.Map import map_linear_probing as mp
from DataStructures.Stack import stack
from DataStructures.List import array_list as al
from DataStructures.Graph import digraph as g


def dfs(graph, source):

    search = {
        "source": source,
        "visited": mp.new_map(g.order(graph), 0.5),
        "edge_to": mp.new_map(g.order(graph), 0.5)
    }

    dfs_vertex(search, graph, source)

    return search


def dfs_vertex(search, graph, vertex):

    mp.put(search["visited"], vertex, True)
    adyacentes = g.adjacents(graph, vertex)

    for i in range(al.size(adyacentes)):

        adyacente = al.get_element(adyacentes, i)

        if not mp.contains(search["visited"], adyacente):

            mp.put(search["edge_to"], adyacente, vertex)
            dfs_vertex(search, graph, adyacente)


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