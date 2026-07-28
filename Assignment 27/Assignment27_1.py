class Bookstore:
    noofbooks = 0

    def __init__(self,name,author):
        self.name = name
        self.author = author

        Bookstore.noofbooks += 1

    def display(self):
        print(f"{self.name} by {self.author} no of books :{Bookstore.noofbooks}")

def main():

    obj1 = Bookstore("Java Programming", "James Gosling")
    obj1.display()

    obj2 = Bookstore("C Programming ", "Dennis Ritchie")
    obj2.display()

if __name__ == "__main__":
    main()