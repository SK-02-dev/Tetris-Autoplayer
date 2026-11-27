from board import Direction, Rotation, Action
from random import Random
import time


class Player:
    def choose_action(self, board):
        raise NotImplementedError


class RandomPlayer(Player):
    def __init__(self, seed=None):
        self.random = Random(seed)

    def print_board(self, board):
        print("--------")
        for y in range(24):
            s = ""
            for x in range(10):
                if (x,y) in board.cells:
                    s += "#"
                else:
                    s += "."
            print(s, y)
                

            

    def choose_action(self, board):
        options = self.getOptions(board)
        bestValue = float("-inf")
        bestMoves = [Direction.Drop]

        for sandbox, moves in options:
            if sandbox.falling is None or not sandbox.alive:
                continue
            else:
                nextOptions = self.getOptions(sandbox)


            for sandbox2, nextMoves in nextOptions:
                value = self.evaluate(board, sandbox2)
                if value>bestValue:
                    bestValue = value
                    bestMoves = moves


        return bestMoves
        

        
    def getOptions(self,board):
        options = []
        

        for r in range(4):
            rotated = board.clone()
            rotatedMoves = []
            landed = False

            for j in range(r):
                landed = rotated.rotate(Rotation.Clockwise)
                rotatedMoves.append(Rotation.Clockwise)

                if landed:
                    break

            if landed:
                options.append((rotated, rotatedMoves))
                continue

            sandbox = rotated.clone()
            sandbox.move(Direction.Drop)
            options.append((sandbox, rotatedMoves + [Direction.Drop]))
        

            for direction in [Direction.Left, Direction.Right]:
                sandbox2 = rotated.clone()
                for i in range(board.width - 1):
                    if direction == Direction.Left and sandbox2.falling.left == 0:
                        break

                    if direction == Direction.Right and sandbox2.falling.right == board.width - 1:
                        break

                    landed = sandbox2.move(direction)
                    sandbox3 = sandbox2.clone()

                    if not landed:
                        sandbox3.move(Direction.Drop)
                        options.append((sandbox3, rotatedMoves + [direction]*(i+1) + [Direction.Drop]))
                    else:
                        options.append((sandbox3, rotatedMoves + [direction]*(i+1)))
                        break    

        return options


    def getHeights(self,board):
        heights = [0] * board.width

        for x, y in board.cells:
            heights[x] = max(heights[x], board.height-y)

        return heights

    def getMaxHeight(self,board):
        heights = self.getHeights(board)
        maxHeight = 0
        for height in heights:
            if (height > maxHeight):
                maxHeight = height

        return maxHeight


    def getBumpiness(self, board):
        heights = self.getHeights(board)
        bumpiness = 0
        i = 1

        while i<len(heights)-1:
            if (heights[i] != heights[i-1]):
                bumpiness = bumpiness + abs(heights[i]-heights[i-1])

            i = i+1


        return bumpiness

    def countHoles(self, board):
        heights = self.getHeight(board)
        return sum(heights) - len(board.cells)


    def evaluate(self, before, after):
        heights = self.getHeights(after)
        holes = sum(heights) - len(after.cells)

        leftGap = heights[1] - heights[0]
        leftGapDanger = max(0, leftGap)



        #holes = self.countHoles(after)
        bumpiness = self.getBumpiness(after)
        points = after.score - before.score
        maxHeight = max(heights)
        heightDanger = max(0, maxHeight-10)
        rightColCells = self.countRightColCells(after)
       

        v = (points/100) - 8*holes - bumpiness - 4*rightColCells - 2*(heightDanger**2) - 2*leftGapDanger

        return v

    def countRightColCells(self, board):
        count = 0
        for y in range(board.height):
            if ((board.width-1), y) in board.cells:
                count = count+1

        return count

SelectedPlayer = RandomPlayer
