class ResourceStore:
    def __init__(self): self.items = {}; self.next_id = 1
    def create(self, title):
        if not title.strip(): raise ValueError("Title required")
        key = self.next_id; self.next_id += 1
        self.items[key] = {"id":key,"title":title}; return self.get(key)
    def get(self, key): return self.items[key].copy()
    def replace(self, key, title):
        if key not in self.items: raise KeyError(key)
        if not title.strip(): raise ValueError("Title required")
        self.items[key] = {"id":key,"title":title}; return self.get(key)
    def delete(self,key): del self.items[key]

if __name__ == "__main__":
    store=ResourceStore(); print(store.create("Chemistry notes")); print(store.replace(1,"Updated notes")); store.delete(1)
