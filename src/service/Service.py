import copy

class Service:

    def __init__(self, repository):
        self.repository = repository

    """
        Add a new list to the list of lists
        :param lst_field: a new list 
        """
    def add_row(self, lst_field):
        return self.repository.add_row(lst_field)

    def get_matrix(self):
        return self.repository.get_matrix()

    """
    Returns the value of a field
    :param position: the position of the field
    """
    def get_field_value(self, position):
        matrix = self.repository.get_matrix()
        for row in matrix:
            for i in range(4):
                if row[i].coord == position:
                    return row[i].value

    """
    Checks if we can move a marble
    :param position1: the position of the marble
    :param position2: the position where we want to move the marble
    :param player_color: the color of the player
    """
    def validate_move(self, position1, position2, player_color):
        pos_row1=position1//10
        pos_row2=position2//10
        pos_col1=position1%10
        pos_col2=position2%10
        if pos_row1<1 or pos_row1>4:
            return False
        if pos_row2<1 or pos_row2>4:
            return False
        if pos_col1<1 or pos_col1>4:
            return False
        if pos_col2<1 or pos_col2>4:
            return False
        if abs(pos_col1-pos_col2)+abs(pos_row1-pos_row2)!=1:
            return False
        else:
            matrix = self.repository.get_matrix()
            for row in matrix:
                for i in range(4):
                    if row[i].coord == position1 and row[i].value != player_color:
                        return False
            for row in matrix:
                for i in range(4):
                    if row[i].coord == position2 and row[i].value != "X":
                        return False
        return True


    """
    Moves a marble
    :param position1: the position of the marble
    :param position2: the position where we want to move the marble
    :param player_color: the color of the player
    """
    def move_marble(self, position1, position2, player_color):
        valid = self.validate_move(position1, position2, player_color)
        if valid:
            matrix = self.repository.get_matrix()
            for row in matrix:
                for i in range(4):
                    if row[i].coord == position1:
                        color = row[i].value
                        row[i].value = "X"
                        break
            for row in matrix:
                for i in range(4):
                    if row[i].coord == position2 and row[i].value == "X":
                        row[i].value = color
                        break
        else:
            raise ValueError("Invalid move")

    """
    Checks if we can capture a marble
    :param position1: the position of the marble
    :param position2: the position where we want to move the marble
    :param player_color: the color of the player
    """
    def validate_capture(self, position1, position2, player_color):
        pos_row1 = position1 // 10
        pos_row2 = position2 // 10
        pos_col1 = position1 % 10
        pos_col2 = position2 % 10
        if pos_row1<1 or pos_row1>4:
            return False
        if pos_row2<1 or pos_row2>4:
            return False
        if pos_col1<1 or pos_col1>4:
            return False
        if pos_col2<1 or pos_col2>4:
            return False
        if abs(pos_col1 - pos_col2) + abs(pos_row1 - pos_row2) != 2:
            return False
        if pos_row1 != pos_row2 and pos_col1 != pos_col2:
            return False
        else:
            mid_pos=(position1+position2)//2
            value_start = self.get_field_value(position1)
            value_mid = self.get_field_value(mid_pos)
            value_dest = self.get_field_value(position2)
            if value_start!=player_color:
                return False
            if value_mid!=player_color:
                return False
            if value_dest==player_color or value_dest=="X":
                return False
        return True

    """
    Captures a marble
    :param position1: the position of the marble
    :param position2: the position where we want to move the marble
    :param player_color: the color of the player
    """
    def capture(self, position1, position2, player_color):
        valid = self.validate_capture(position1, position2, player_color)
        if valid:
            matrix = self.repository.get_matrix()
            for row in matrix:
                for i in range(4):
                    if row[i].coord == position1:
                        color = row[i].value
                        row[i].value = "X"
                        break
            for row in matrix:
                for i in range(4):
                    if row[i].coord == position2:
                        row[i].value = color
                        break
        else:
            raise ValueError("Invalid capture")

    """
    Checks all the possible moves
    :param player_color: the color of the player
    """
    def get_all_possible_moves(self, player_color):
        moves = []
        matrix = self.repository.get_matrix()
        for row in matrix:
            for i in range(4):
                if row[i].value == player_color:
                    t=self.validate_move(row[i].coord, row[i].coord+10, player_color)
                    if t:
                        moves.append((row[i].coord, row[i].coord+10, "move"))
                    t = self.validate_move(row[i].coord, row[i].coord - 10, player_color)
                    if t:
                        moves.append((row[i].coord, row[i].coord - 10, "move"))
                    t = self.validate_move(row[i].coord, row[i].coord + 1, player_color)
                    if t:
                        moves.append((row[i].coord, row[i].coord + 1, "move"))
                    t = self.validate_move(row[i].coord, row[i].coord -1, player_color)
                    if t:
                        moves.append((row[i].coord, row[i].coord -1, "move"))

                    t = self.validate_capture(row[i].coord, row[i].coord + 20, player_color)
                    if t:
                        moves.append((row[i].coord, row[i].coord + 20, "capture"))
                    t = self.validate_capture(row[i].coord, row[i].coord - 20, player_color)
                    if t:
                        moves.append((row[i].coord, row[i].coord - 20, "capture"))
                    t = self.validate_capture(row[i].coord, row[i].coord + 2, player_color)
                    if t:
                        moves.append((row[i].coord, row[i].coord + 2, "capture"))
                    t = self.validate_capture(row[i].coord, row[i].coord - 2, player_color)
                    if t:
                        moves.append((row[i].coord, row[i].coord - 2, "capture"))
        return moves

    """
    Evaluates the board
    :param player_color: the color of the player
    """
    def evaluate_board(self, player_color):
        score=0
        matrix = self.repository.get_matrix()
        for row in matrix:
            for i in range(4):
                if row[i].value == player_color:
                    score+=1
                if row[i].value != player_color and row[i].value != "X":
                    score-=1
        return score

    """
    Makes a move on the copy of the board
    :param move: a possible move(move or capture)
    :param player_color: the color of the player
    """
    def apply_move_on_copy(self, move, player_color):
        new_service = copy.deepcopy(self)
        type=move[2]
        if type=="move":
            new_service.move_marble(move[0], move[1], player_color)
        elif type=="capture":
            new_service.capture(move[0], move[1], player_color)
        return new_service

    """
    The AI algorithm
    :param depth: how many steps ahead it calculates
    :param maximizing_player: It decides if calculate a min or max
    :param current_color: the current color
    :param ai_color: the color of the AI
    """
    def minimax(self, depth, maximizing_player, current_color, ai_color):
        if depth==0:
            return self.evaluate_board(ai_color)
        if current_color == "W":
            next_color = "B"
        else:
            next_color = "W"
        possible_moves = self.get_all_possible_moves(current_color)
        if not possible_moves:
            return self.evaluate_board(ai_color)
        if maximizing_player:
            max_eval = -1000
            for move in possible_moves:
                new_game_state = self.apply_move_on_copy(move, current_color)
                eval = new_game_state.minimax(depth - 1, False, next_color, ai_color)
                max_eval = max(eval, max_eval)
            return max_eval
        else:
            min_eval = 1000
            for move in possible_moves:
                new_game_state = self.apply_move_on_copy(move, current_color)
                eval = new_game_state.minimax(depth - 1, True, next_color, ai_color)
                min_eval = min(eval, min_eval)
            return min_eval

    """
    Checks what is the best move
    :param player_color: the color of the player
    :param depth: how many steps ahead it calculates 
    """
    def get_best_move(self, player_color, depth):
        best_score = -1000
        best_move = None
        possible_moves = self.get_all_possible_moves(player_color)
        if player_color == "W":
            next_color = "B"
        else:
            next_color = "W"
        for move in possible_moves:
            new_game_state = self.apply_move_on_copy(move, player_color)
            score = new_game_state.minimax(depth - 1, False, next_color, player_color)
            if score > best_score:
                best_score = score
                best_move = move
        return best_move

    """
    Checks if the game is over
    :param player_color: the color of the player
    """
    def game_over(self, player_color):
        score = 0
        matrix = self.repository.get_matrix()
        for row in matrix:
            for i in range(4):
                if row[i].value == player_color:
                    score += 1
        if score <= 1:
            return True
        possible_moves = self.get_all_possible_moves(player_color)
        if len(possible_moves) == 0:
            return True
        return False

