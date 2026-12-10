class Charset:
    def __init__(self, characters: str):
        self.characters = list(dict.fromkeys(characters))
        if not self.characters: raise ValueError("charset must not be empty")
        self.char_to_idx = {c:i+1 for i,c in enumerate(self.characters)}
        self.idx_to_char = {i+1:c for i,c in enumerate(self.characters)}
        self.blank_idx = 0
    @property
    def num_classes(self): return len(self.characters)+1
    def encode(self, text):
        unknown = sorted(set(text)-set(self.char_to_idx))
        if unknown: raise ValueError(f"Unknown characters: {unknown}")
        return [self.char_to_idx[c] for c in text]
    def decode(self, seq):
        out=[]; prev=None
        for i in seq:
            i=int(i)
            if i != 0 and i != prev: out.append(self.idx_to_char.get(i,""))
            prev=i
        return "".join(out)
