from src.domain.Domain import Field
from src.repository.Repository import Repository
from src.service.Service import Service
from texttable import Texttable


class UI:

    def __init__(self, service):
        self.service = service

    def starting_values_W(self):
        field1 = Field(11, "B")
        field2 = Field(12, "B")
        field3 = Field(13, "B")
        field4 = Field(14, "B")
        lst_field = [field1, field2, field3, field4]
        self.service.add_row(lst_field)
        field1 = Field(21, "B")
        field2 = Field(22, "B")
        field3 = Field(23, "B")
        field4 = Field(24, "B")
        lst_field = [field1, field2, field3, field4]
        self.service.add_row(lst_field)
        field1 = Field(31, "W")
        field2 = Field(32, "W")
        field3 = Field(33, "W")
        field4 = Field(34, "W")
        lst_field = [field1, field2, field3, field4]
        self.service.add_row(lst_field)
        field1 = Field(41, "W")
        field2 = Field(42, "W")
        field3 = Field(43, "W")
        field4 = Field(44, "W")
        lst_field = [field1, field2, field3, field4]
        self.service.add_row(lst_field)

    def starting_values_B(self):
        field1 = Field(11, "W")
        field2 = Field(12, "W")
        field3 = Field(13, "W")
        field4 = Field(14, "W")
        lst_field = [field1, field2, field3, field4]
        self.service.add_row(lst_field)
        field1 = Field(21, "W")
        field2 = Field(22, "W")
        field3 = Field(23, "W")
        field4 = Field(24, "W")
        lst_field = [field1, field2, field3, field4]
        self.service.add_row(lst_field)
        field1 = Field(31, "B")
        field2 = Field(32, "B")
        field3 = Field(33, "B")
        field4 = Field(34, "B")
        lst_field = [field1, field2, field3, field4]
        self.service.add_row(lst_field)
        field1 = Field(41, "B")
        field2 = Field(42, "B")
        field3 = Field(43, "B")
        field4 = Field(44, "B")
        lst_field = [field1, field2, field3, field4]
        self.service.add_row(lst_field)

    # def print_matrix(self):
    #     print()
    #     matrix = self.service.get_matrix()
    #     for row in matrix:
    #         for i in range(4):
    #             print(row[i].value, end=" ")
    #         print()
    #     print()

    def print_matrix(self):
        print()
        t = Texttable()
        t.set_cols_align(["c", "c", "c", "c", "c"])
        t.set_cols_width([3, 5, 5, 5, 5])
        t.header(["/", "1", "2", "3", "4"])
        symbols = {
            "W": "⚪",
            "B": "⚫",
            "X": "   "
        }
        matrix = self.service.get_matrix()
        for i in range(4):
            display_row = [i + 1]
            for j in range(4):
                val = matrix[i][j].value
                display_row.append(symbols[val])
            t.add_row(display_row)
        print(t.draw())
        print()

    def start(self):

        color=0
        while color != 1 and color != 2:
            print("""
                What color do you want to play with?

                    1--White
                    2--Black
                    """)
            try:
                color = int(input())
            except ValueError:
                pass
        if color == 1:
            self.starting_values_W()
            user_color="W"
            ai_color="B"
        elif color == 2:
            self.starting_values_B()
            user_color="B"
            ai_color="W"

        first=0
        while first != 1 and first != 2:
            print("""
                Who goes first?

                    1--Me
                    2--Computer
                    """)
            try:
                first = int(input())
            except ValueError:
                pass
        if first == 1:
            if color == 1:
                current_turn="W"
            else:
                current_turn="B"
        else:
            if color == 1:
                current_turn="B"
            else:
                current_turn="W"

        while True:
            self.print_matrix()

            if self.service.game_over(current_turn):
                if current_turn == user_color:
                    print("GAME OVER!")
                    print("AI won!")
                else:
                    print("GAME OVER!")
                    print("You won!")
                break
            if current_turn == user_color:
                task=0
                while task != 1 and task != 2:
                    print("""
                                        What do you want to do?

                                            1--Move a marble
                                            2--Capture
                                                        """)
                    try:
                        task = int(input())
                    except ValueError:
                        pass
                if task == 1:
                    t=True
                    while t:
                        try:
                            position1 = int(input("Which marble do you want to move? "))
                            position2 = int(input("Where do you want to move? "))
                            t=False
                        except ValueError:
                            pass
                    try:
                        if color == 1:
                            self.service.move_marble(position1, position2, "W")
                        else:
                            self.service.move_marble(position1, position2, "B")
                        if color == 1:
                            current_turn = "B"
                        else:
                            current_turn = "W"
                    except ValueError as e:
                        print(e)
                if task == 2:
                    t = True
                    while t:
                        try:
                            position1 = int(input("Which marble do you want to move? "))
                            position2 = int(input("Where do you want to move? "))
                            t = False
                        except ValueError:
                            pass
                    try:
                        if color == 1:
                            self.service.capture(position1, position2, "W")
                        else:
                            self.service.capture(position1, position2, "B")
                        if color == 1:
                            current_turn = "B"
                        else:
                            current_turn = "W"
                    except ValueError as e:
                        print(e)
            else:
                print("The computer is thinking...")
                best_move = self.service.get_best_move(ai_color, 6)
                if best_move:
                    if best_move[2] == "move":
                        self.service.move_marble(best_move[0], best_move[1], ai_color)
                    else:
                        self.service.capture(best_move[0], best_move[1], ai_color)
                    current_turn = user_color



repository = Repository()
service = Service(repository)
ui = UI(service)
ui.start()
