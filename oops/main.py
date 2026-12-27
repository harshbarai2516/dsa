class SearchEngine:

    def __init__(self, name: str):
        self.name = name

    def display_info(self):
        print(f"Search Engine: {self.name}")

    def search(self, query: str):
        raise NotImplementedError("Implement search in subclass")



class Employee:

    def work(self):
        print("Employee is working")


class Developer(Employee):

    def work(self):
        print("Developer is writing code")


class Manager(Employee):

    def work(self):
        print("Manager is managing the team")




