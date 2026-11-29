import heapq
from collections import Counter


# 1. 허프만 트리의 노드 (leaf: 문자, 내부 노드: 왼쪽/오른쪽 자식)
class Node:
    def __init__(self, freq, char=None, left=None, right=None):
        self.freq = freq
        self.char = char
        self.left = left
        self.right = right

    # 1-1. 우선순위 큐에서 빈도가 작은 노드가 먼저 나오도록 비교
    def __lt__(self, other):
        return self.freq < other.freq


# 2. 허프만 트리 만들기
def make_huffman_tree(freq):
    heap = []

    # 2-1. 각 문자의 빈도수로 최소 힙 만들기
    for char in freq:
        heapq.heappush(heap, Node(freq[char], char))

    # 2-2. 빈도가 가장 낮은 두 노드를 합쳐 새 노드 만들기 (하나 남을 때까지)
    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        heapq.heappush(heap, Node(a.freq + b.freq, left=a, right=b))

    return heap[0]


# 3. 트리를 따라가며 코드 만들기 (왼쪽 0, 오른쪽 1)
def make_code(node, code, table):
    if node.char is not None:
        table[node.char] = code
        return

    make_code(node.left, code + "0", table)
    make_code(node.right, code + "1", table)


# 4. 테스트
if __name__ == "__main__":
    text = "aaabaacdd"

    root = make_huffman_tree(Counter(text))

    table = {}
    make_code(root, "", table)

    print(table)   # {'d': '00', 'b': '010', 'c': '011', 'a': '1'} (슬라이드와 0/1 배치만 다름)

    bits = sum(len(table[c]) for c in text)
    print(bits)    # 15