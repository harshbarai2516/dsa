class SearchEngine:

    def __init__(self, name: str):
        self.name = name

    def display_info(self):
        print(f"Search Engine: {self.name}")

    def search(self, query: str):
        raise NotImplementedError("Implement search in subclass")


class KeywordSearch(SearchEngine):

    def __init__(self, name: str, max_results: int):
        super().__init__(name)
        self.max_results = max_results

    def search(self, query: str):
        print(f"Keyword search for {query}")
        print(f"Maximum results: {self.max_results}")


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


dev = Developer()
manager = Manager()

dev.work()
manager.work()

keyword = KeywordSearch("BM25", 10)
vector = VectorSearch("pgvector", 1536)

keyword.display_info()
keyword.search("Machine Learning")

vector.display_info()
vector.search("Machine Learning")