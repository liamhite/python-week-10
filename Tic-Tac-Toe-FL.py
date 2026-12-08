
class  TicTacToeGame:
 
    def __init__(self):
     self.board = ["0", "1", "2", "3", "4", "5", "6", "7", "8"]
     self.spacesFilled = [[],[]]
     self.wins = [
       [0, 1, 2],
       [3, 4, 5],
       [6, 7, 8],
       [0, 3, 6],
       [1, 4, 7],
       [2, 5, 8],
       [0, 4, 8],
       [2, 4, 6]
       ]

    def checkWin(self, symbol):
       contained = False
       for I in self.wins:
         if symbol == "X":
           contained = set(I).issubset(self.spacesFilled[0])       
         else:
           contained = set(I).issubset(self.spacesFilled[1])
         if contained:         
          break

       return contained

    def performMove(self, position, symbol):
       if position < 0 or position > 8:
          raise ValueError("That is not available")
       if position in self.spacesFilled[0] or position in self.spacesFilled[1]:
          raise ValueError("That spot is not available")
          
       self.board[position] = symbol
       if symbol == "X":
         self.spacesFilled[0].append(position)
       else:
         self.spacesFilled[1].append(position)

    def display(self):
        print(f"{self.board[0]} | {self.board[1]} | {self.board[2]}")
        print("--+---+--")
        print(f"{self.board[3]} | {self.board[4]} | {self.board[5]}")
        print("--+---+--")
        print(f"{self.board[6]} | {self.board[7]} | {self.board[8]}")
        print()



game = TicTacToeGame()

print("  Welcom to the Tic-Tac-Toe-Game")
print("         Player 1 = X")
print("         Player 2 = O")
print()
count = 0

while count < 9:

    validInput = False
    while validInput != True:
      try:
        game.display()
        position1 = int(input("Player 1 pick a square "))
        validInput = True
        game.performMove(position1, "X")
        win = game.checkWin("X")
        print()
        if win == True:
          print("Player 1 WINS")
          count = 9
        count += 1

      except ValueError as e:
        error_message = str(e)
        print(error_message)

    validInput = False

    while validInput != True and count < 9:
      try:  
        game.display()
        position1 = int(input("Player 2 pick a square "))
        validInput = True
        game.performMove(position1, "O")
        win = game.checkWin("O")
        print()
        if win == True:
          print("Player 2 WINS")
          count = 9
        count += 1
    
      except ValueError as e:
        error_message = str(e)
        print(error_message)











 
#   game.performMove(0, "X")
#   game.performMove(8, "X")
#   game.performMove(4, "X")
# except ValueError as e:

# game.display()
# print(game.spacesFilled)
# print(game.board)
# print(game.checkWin("X"))






