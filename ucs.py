import heapq
def ucs(graph,start,goal):
    queue=[(0,start,[])]

    while queue:
        cost,current,path=heapq.heappop(queue)
        if current==goal:
            return cost,path+[current]

        for n,n_cost in graph[current].items():
            heapq.heappush(queue,(n_cost+cost,n,path+[current]))

    return float("inf"),[]
graph = {
'A': {'B': 1, 'C': 2},
'B': {'D': 3},
'C': {'E': 2},
'D': {'F': 4, 'E': 2},
'E': {'D': 4, 'A': 3, 'G': 1},
'F': {'G': 1},
'G': {}
}
cost,path=ucs(graph, 'A', 'G')
if path:
    print('-->'.join(path))
    print(cost)
