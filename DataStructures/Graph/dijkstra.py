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

    vertices = g.vertices(graph)

    for i in range(al.size(vertices)):

        vertex = al.get_element(vertices, i)

        mp.put(search["dist_to"], vertex, float("inf"))

    mp.put(search["dist_to"], source, 0)

    pq.insert(search["pq"], 0, source)

    while not pq.is_empty(search["pq"]):

        current = pq.delMin(search["pq"])

        if mp.contains(search["visited"], current):
            continue

        mp.put(search["visited"], current, True)

        relax(search, graph, current)

    return search


def relax(search, graph, vertex):

    current_distance = mp.get(
        search["dist_to"],
        vertex
    )

    edges = g.edges_vertex(graph, vertex)

    for i in range(al.size(edges)):

        edge = al.get_element(edges, i)

        destination = e.to(edge)

        weight = e.weight(edge)

        new_distance = current_distance + weight

        old_distance = mp.get(
            search["dist_to"],
            destination
        )

        if new_distance < old_distance:

            mp.put(
                search["dist_to"],
                destination,
                new_distance
            )

            mp.put(
                search["edge_to"],
                destination,
                vertex
            )

            pq.insert(
                search["pq"],
                new_distance,
                destination
            )


def dist_to(search, vertex):

    return mp.get(
        search["dist_to"],
        vertex
    )


def has_path_to(search, vertex):

    return mp.get(
        search["dist_to"],
        vertex
    ) != float("inf")


def path_to(search, vertex):

    if not has_path_to(search, vertex):
        return None

    path = stack.new_stack()

    current = vertex

    while current != search["source"]:

        stack.push(path, current)

        current = mp.get(
            search["edge_to"],
            current
        )

    stack.push(path, search["source"])

    return path