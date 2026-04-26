import time
import tracemalloc
from collections import deque

def graphInit():
    vertexA = 12
    vertexB = 15

    listA = [[] for _ in range(vertexA)]
    listA[0].append(2)
    listA[0].append(3)
    listA[0].append(7)
    listA[0].append(8)

    listA[1].append(2)
    listA[1].append(3)
    listA[1].append(4)

    listA[2].append(0)
    listA[2].append(1)

    listA[3].append(0)
    listA[3].append(1)
    listA[3].append(5)

    listA[4].append(1)
    listA[4].append(6)
    
    listA[5].append(3)
    listA[5].append(7)

    listA[6].append(4)
    listA[6].append(9)
    listA[6].append(11)

    listA[7].append(0)
    listA[7].append(5)

    listA[8].append(0)
    listA[8].append(10)

    listA[9].append(6)
    listA[9].append(11)

    listA[10].append(8)

    listA[11].append(6)
    listA[11].append(9)

    
    listB = [[] for _ in range(vertexB)]
    listB[0].append(1)
    listB[0].append(2)

    listB[1].append(3)
    listB[1].append(6)

    listB[2].append(3)

    listB[3].append(4)

    listB[4].append(5)
    listB[4].append(10)

    listB[5].append(6)
    listB[5].append(7)
    listB[5].append(12)

    listB[6].append(7)
    listB[6].append(10)
    listB[6].append(11)
    listB[6].append(13)

    listB[7].append(8)

    listB[8].append(9)

    listB[9].append(3)
    listB[9].append(7)

    listB[10].append(5)
    listB[10].append(11)

    listB[12].append(14)
    
    listB[13].append(14)

    return listA, listB

def listToMatrix(adjlist):
    V = len(adjlist)
    matrix = [[0 for _ in range(V)] for _ in range(V)]

    for i in range(V):
        for neighbor in adjlist[i]:
            matrix[i][neighbor] = 1

    return matrix


def BFS_list(start, adjlist, target=None):
    queue = deque([start])
    visited = set([start])
    
    while queue:
        current = queue.popleft()

        if current == target:
            print(f"Target found: {target}, total visits: {len(visited)}")
            return len(visited)

        print(current, end=" ")

        for neighbor in adjlist[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    print("")

def DFS_list(start, adjlist, target=None):
    stack = deque([start])
    visited = set([start])

    while stack:
        current = stack.pop()

        if current == target:
            print(f"Target found: {target}, total visits: {len(visited)}")
            return len(visited)        

        print(current, end=" ")

        for neighbor in adjlist[current]:
            if neighbor not in visited:
             visited.add(neighbor)
             stack.append(neighbor)
    print("")

def BFS_matrix(start, adjMatrix, target=None):
    V = len(adjMatrix)
    queue = deque([start])
    visited = set([start])

    while queue:
        current = queue.popleft()

        if current == target:
            print(f"Target found: {target}, total visits: {len(visited)}")
            return len(visited)

        print(current, end=" ")

        for neighbor in range(V):
            if adjMatrix[current][neighbor] == 1 and neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    print("")

def DFS_matrix(start, adjMatrix, target=None):
    V = len(adjMatrix)
    stack = deque([start])
    visited = set([start])

    while stack:
        current = stack.pop()

        if current == target:
            print(f"Target found: {target}, total visits: {len(visited)}")
            return len(visited)
        
        print(current, end=" ")

        for neighbor in range(V):
            if adjMatrix[current][neighbor] == 1 and neighbor not in visited:
                visited.add(neighbor)
                stack.append(neighbor)
    print("")

def avgTimeMemory(searchMethod, graph, first, target=None):
    reps = 5
    avgTime = 0.0
    avgMem = 0.0
    for i in range(reps):
        print(f"Loop {i}")

        tracemalloc.start()
        start = time.perf_counter()

        searchMethod(first, graph, target)

        end = time.perf_counter()
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        duration = (end - start) * 1000
        print(f"End - - Stats: {duration} ms  |   {peak / 1024:.2f} KiB\n")

        avgTime += duration
        avgMem = avgMem + (peak / 1024)
    avgTime = avgTime / reps
    avgMem = avgMem / reps
    print(f"Averge Runtime: {avgTime}ms\nAverage memory: {avgMem:.2f} KiB")


def main():
    print("Hello ")
    listA, listB = graphInit()
    matrixA, matrixB = listToMatrix(listA), listToMatrix(listB)

    print(f"Graph A: {listA}\n\nGraph B: {listB}\n\n")
    print("Graph A")
    for row in matrixA:
        print(row)

    print("\n\n")

    print("Graph A")
    for row in matrixB:
        print(row)

    print("List A ----------------------------\n**BFS**", end="")
    avgTimeMemory(BFS_list, listA, 0, 7)
    print("**DFS**")
    avgTimeMemory(DFS_list, listA, 0, 7)
    print("Adjacency Matrix ver.")
    avgTimeMemory(BFS_matrix, matrixA, 0, 7)
    print("**DFS**")
    avgTimeMemory(DFS_matrix, matrixA, 0, 7)

    print("List B ----------------------------\n**BFS**")
    avgTimeMemory(BFS_list, listB, 0, 14)
    print("**DFS**")
    avgTimeMemory(DFS_list, listB, 0, 14)
    print("Adjacency Matrix ver.")
    avgTimeMemory(BFS_matrix, matrixB, 0, 14)
    print("**DFS**")
    avgTimeMemory(DFS_matrix, matrixB, 0, 14)

if __name__ == "__main__":
    main()