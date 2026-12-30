# Chapter 19.5: Huffman coding for data compression.
import heapq


class HuffmanNode:
    def __init__(self, char=None, weight=0, left=None, right=None):
        self.char = char
        self.weight = weight
        self.left = left
        self.right = right

    def __lt__(self, other):
        return self.weight < other.weight


def build_tree(text):
    freq = {}
    for ch in text:
        freq[ch] = freq.get(ch, 0) + 1
    heap = [HuffmanNode(ch, w) for ch, w in freq.items()]
    heapq.heapify(heap)
    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        heapq.heappush(heap, HuffmanNode(None, left.weight + right.weight, left, right))
    return heap[0] if heap else None


def build_codes(node, prefix="", codes=None):
    if codes is None:
        codes = {}
    if node is None:
        return codes
    if node.char is not None:
        codes[node.char] = prefix or "0"
    build_codes(node.left, prefix + "0", codes)
    build_codes(node.right, prefix + "1", codes)
    return codes


def encode(text, codes):
    return "".join(codes[ch] for ch in text)


def decode(bits, root):
    result = []
    node = root
    for bit in bits:
        node = node.left if bit == "0" else node.right
        if node.char is not None:
            result.append(node.char)
            node = root
    return "".join(result)


if __name__ == "__main__":
    text = "mississippi"
    root = build_tree(text)
    codes = build_codes(root)
    bits = encode(text, codes)
    print("codes:", codes)
    print("bits:", bits, len(bits), "vs", len(text) * 8)
    print("decoded:", decode(bits, root))
