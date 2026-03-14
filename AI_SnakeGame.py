import sys
sys.path.append(r"C:\\Users\\ACER\\AppData\\Local\\Programs\\Python\\Python313\\Lib\\site-packages")
from snake.game import Game, GameConf, GameMode

greedy = "GreedySolver"
hamilton = "HamiltonSolver"

normal = GameMode.NORMAL

conf = GameConf()
conf.solver_name = hamilton
conf.mode = normal
print("Solver: %s " % (conf.solver_name))
print("Mode: %s"  %(conf.mode))
Game(conf).run()
