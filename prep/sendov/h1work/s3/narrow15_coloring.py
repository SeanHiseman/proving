"""Check the 96-color certificate from the narrow-center proof on its actual graph."""
from narrow_words import separation_graph


if __name__ == "__main__":
    k = 15
    vertices, neighbors = separation_graph(k)
    colors = {}
    for i,(side,word) in enumerate(vertices):
        special = side==0 and bool(word & (1 << 2))
        first,last = (4,k-2) if special else (3,k-1)
        key = special,tuple(bool(word & (3 << c)) for c in range(first,last+1,2))
        group = colors.get(key,0)
        assert not group & neighbors[i]
        colors[key] = group | (1 << i)
    assert len(colors)<=96
    print(len(vertices),"vertices,",len(colors),"independent color classes")
    print("15 97 UNSAT")
