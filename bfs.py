graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

visited = []
queue = []

def bfs(v):

    visited.append(v)
    queue.append(v)

    while queue:

        s = queue.pop(0)

        print(s, end=" ")

        for n in graph[s]:

            if n not in visited:

                visited.append(n)

                queue.append(n)

        if queue:
            bfs(queue[0])

        return

bfs('A')
