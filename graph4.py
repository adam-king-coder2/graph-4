graph = {

"A": ['A','B','C'],
"B": ["E"],
"C": [],
"D": ["B","C","E"],
"E": []

}
for node in graph:
    print(node,"----",graph[node])

