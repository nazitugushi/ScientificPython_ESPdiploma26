import time
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.colors import ListedColormap
import matplotlib.animation as animation  # at the top of the file

BLUE = ListedColormap(["#ABB426", "blue"]) # you can change the color to whatever you like

class GoF:

    def __init__(self, filename):
        self.field = np.loadtxt(filename).T  #read the file with numpy and transpose (cause of the way I created the file)
        self.new_field = np.zeros(self.field.shape) #put zeros there - this is a second array, for the next generation
        self.N, self.M = self.field.shape  #they are dimensions, N = number of rows, M = number of columns.
        self.generation = 0  #Starts counting generations from zero.

    def show(self):
        plt.imshow(self.field, cmap=BLUE)
        plt.title(f"generation {self.generation}")
        plt.show() #or save


    def check_life(self, value, nsum): #put all the ifs here
        if (value == 1) and (nsum < 2 or nsum > 3): # If the cell is alive, It survives with 2 or 3 neighbours
            return 0
        if (value == 1) and (nsum == 2 or nsum == 3): 
            return 1
        if (value == 0) and (nsum == 3): # If the cell is dead, It becomes alive with exactly 3 neighbours
            return 1
        else:
            return 0 
         
    def evolve(self):   # here you need to get the new "generation"
        for i in range(1, self.N-1): # Loop over the interior rows
            for j in range(1, self.M-1): # Loop over the interior columns
                nsum = np.sum(self.field[i-1:i+2, j-1:j+2]) - self.field[i,j] # For every cell add up its 8 neighbours
                self.new_field[i,j] = self.check_life(self.field[i,j], nsum) # write the result of check_life into new_field,  # swap the fields
        self.field, self.new_field = self.new_field, self.field  #Replace the old field with the new field
        self.generation += 1 #increase "generation"
        

    def run(self, nsteps):
        for i in range(nsteps): #call evolve nsteps times
            self.evolve()

    def save_gif(self, filename, nsteps, fps=5):
        fig, ax = plt.subplots()
        image = ax.imshow(self.field, cmap=BLUE) #change the color if you wish

        def update(frame): # FuncAnimation calls this with frame = 0, 1, 2, ...
            if frame > 0:  # frame 0 is the picture we already have
                self.evolve()
            image.set_data(self.field)  # replace the numbers behind the picture
            ax.set_title(f"generation {self.generation}")
            return [image]

        anim = animation.FuncAnimation(fig, update, frames=nsteps + 1, interval=1000 / fps)
        anim.save(filename, writer=animation.PillowWriter(fps=fps))
        plt.close(fig)

    def check_life_array(field, nsum):
        survive = (field == 1) & ((nsum == 2) | (nsum == 3))
        born = (field == 0) & (nsum == 3)
        new_field = np.where(survive | born, 1, 0)
        return new_field

#game = GoF("/home/nazi/ScientificPython_ESPdiploma26/data/ships.txt") #make sure you have the right path
#print(game.N, game.M, game.field.sum())   # should be 40 64 66.0
#game.show() 
   
game = GoF("/home/nazi/ScientificPython_ESPdiploma26/data/ships.txt")
print(game.N, game.M)
game.show()  
#game.run(30)
#game.show() 
game.save_gif("Game_of_Life.gif", 30, fps=5)