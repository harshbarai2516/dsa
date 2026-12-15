class SearchEngine:

    def __init__(self, name: str):
        self.name = name

    def display_info(self):
        print(f"Search Engine: {self.name}")

    def search(self, query: str):
        raise NotImplementedError("Implement search in subclass")



class VectorSearch(SearchEngine):

    def __init__(self, name: str, dimensions: int):
        super().__init__(name)
        self.dimensions = dimensions

    def search(self, query: str):
        print(f"Vector search for {query}")
        print(f"Embedding dimensions: {self.dimensions}")



class Employee:

    def work(self):
        print("Employee is working")


class Developer(Employee):

    def work(self):
        print("Developer is writing code")


class Manager(Employee):

    def work(self):
        print("Manager is managing the team")




