BFS(Graph, Start):
    Create an empty visited set
    Create an empty queue
    Add Start to queue
    Mark Start as visited

    WHILE queue is not empty:
        Remove the front node
        Print the node

        FOR each neighbour of the node:
            IF neighbour is not visited:
                Mark neighbour as visited
                Add neighbour to queue

    END WHILE
END BFS

DFS(Graph, Node, Visited):
    IF Node is not visited:
        Print Node
        Mark Node as visited

        FOR each neighbour of Node:
            DFS(Graph, neighbour, Visited)

    END IF
END DFS
