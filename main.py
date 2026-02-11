import random
random.seed(1234)

class Guest:
    def __init__(self, name: str,surname: str, age: int) -> None:
        if not isinstance(name, str):
            raise TypeError('Name must be a string')
        if not isinstance(surname, str):
            raise TypeError('Surname must be a string')
        if not isinstance(age, int):
            raise TypeError('Age must be an integer')
        self.name = name
        self.surname = surname
        self.age = age
    __slots__ = ['name', 'surname', 'age']
    def __str__(self) -> str:
        return f'{self.name} {self.surname}, lat {self.age}.'
class Table:
    def __init__(self, guests: list, shape: str) -> None:
        if not isinstance(guests, list):
            raise TypeError('Guest list must be a list')
        if not isinstance(shape, str):
            raise TypeError('Shape must be a string')
        if shape not in ['circle', 'rectangle']:
            raise ValueError('Shape must be either "circle" or "rectangle"')
        self.guests = guests
        self.shape = shape
        if shape == 'circle':
            self.matrix = [guests]
        if shape == 'rectangle':
            div = len(guests) // 2
            self.guests1 = guests[:div]
            self.guests2 = guests[div:]
            self.matrix = [self.guests1, self.guests2]

        self.score = 0
        self.score = self.calculate_score()


    def calculate_score(self) -> float:
        if self.shape == 'circle':
            for i in range(len(self.guests)):
                self.score += (abs(self.guests[i].age - self.guests[i - 1].age) + abs(self.guests[i].age - self.guests[(i + 1) % len(self.guests)].age)) / 2
            self.score /= len(self.guests)
            self.score = round(self.score, 2)
        if self.shape == 'rectangle':
            guests1_score = (abs(self.guests1[0].age - self.guests1[1].age) + abs(self.guests1[0].age - self.guests2[0].age) + abs(self.guests1[0].age - self.guests2[1].age) +
            abs(self.guests1[-1].age - self.guests1[-2].age) + abs(self.guests1[-1].age - self.guests2[-2].age) + abs(self.guests1[-1].age - self.guests2[-1].age))/3
            guests2_score = (abs(self.guests2[0].age - self.guests2[1].age) + abs(self.guests2[0].age - self.guests1[0].age) + abs(self.guests2[0].age - self.guests1[1].age) +
            abs(self.guests2[-1].age - self.guests2[-2].age) + abs(self.guests2[-1].age - self.guests1[-2].age) + abs(self.guests2[-1].age - self.guests1[-1].age))/3
            for i in range(1, len(self.guests1) - 1):
                guests1_score += (abs(self.guests1[i].age - self.guests1[i-1].age) + abs(self.guests1[i].age - self.guests1[i+1].age) + abs(self.guests1[i].age - self.guests2[i+1].age)
                                  + abs(self.guests1[i].age - self.guests2[i-1].age) + abs(self.guests1[i].age - self.guests2[i].age))/5
                guests2_score += (abs(self.guests2[i].age - self.guests2[i-1].age) + abs(self.guests2[i].age - self.guests2[i + 1].age) + abs(self.guests2[i].age - self.guests1[i + 1].age)
                                 + abs(self.guests2[i].age - self.guests1[i - 1].age) + abs(self.guests2[i].age - self.guests1[i].age))/5
            guests1_score /= len(self.guests1)
            guests2_score /= len(self.guests2)
            self.score = round(((guests1_score + guests2_score) / 2),2)
        return self.score
    def __str__(self) -> str:
        string = ""
        if self.shape == 'circle':
            for g in self.guests:
                string += f"{g.name}_{g.surname}_{g.age}" + "\n"


        if self.shape == 'rectangle':
            for a, b in zip(self.guests1, self.guests2):
                string += f"{a.name}_{a.surname}_{a.age} || {b.name}_{b.surname}_{b.age}\n"
        string += f"score: {self.score}"
        return string


def main():
    guests_list = load_guests("guests_names.csv")
    print("Guest list:")
    for guest in guests_list:
        print(guest)

    print("\nInitial seating:\n")
    initial_rect_table = Table(guests_list.copy(), 'rectangle')
    print("Rectangular table:")
    print(initial_rect_table)

    initial_circ_table = Table(guests_list.copy(), 'circle')
    print("Circular table:")
    print(initial_circ_table)
    print("\n")

    random.seed(1234)

    best_circle = None
    best_rectangle = None
    min_score_circle = float('inf')
    min_score_rectangle = float('inf')

    for _ in range(10000):
        random.shuffle(guests_list)
        circ_table = Table(guests_list.copy(), 'circle')
        if circ_table.score < min_score_circle:
            min_score_circle = circ_table.score
            best_circle = circ_table

        rect_table = Table(guests_list.copy(), 'rectangle')
        if rect_table.score < min_score_rectangle:
            min_score_rectangle = rect_table.score
            best_rectangle = rect_table

    print("Best seating:\n")
    print("Rectangular table:")
    print(best_rectangle)
    print("\nCircular table:")
    print(best_circle)

def load_guests(filename) -> list:
    guests = []
    with open(filename, encoding="utf-8") as file:
        for line in file:
            line = line.strip().split(',')
            name = line[0]
            surname = line[1]
            age = int(line[2])
            guest = Guest(name=name, surname=surname, age=age)
            guests.append(guest)
        if len(guests) % 2 != 0:
            raise ValueError('Guests number must be even')
    return guests

if __name__ == '__main__':
    main()