
import arcade
from Cell import Cell

import random 


class Main(arcade.Window):

    WIDTH = 1200
    HEIGHT = 600
    LINE_WIDTH = 1
    CELL_SIZE = 50

    def __init__(self):
        super().__init__(self.WIDTH, self.HEIGHT, "HEJJ!!")        
        
        self.cells = []
        for row in range(self.HEIGHT // self.CELL_SIZE):
            cells_row = []
            for col in range(self.WIDTH // self.CELL_SIZE):
                cells_row.append(Cell(row, col))
            self.cells.append(cells_row)
        
        
        for row in range(len(self.cells)):
            for col in range(len(self.cells[row])):
                if row > 0:
                    self.cells[row][col].neighbors.append(self.cells[row-1][col])
                if row < len(self.cells) - 1:
                    self.cells[row][col].neighbors.append(self.cells[row+1][col])
                if col > 0:
                    self.cells[row][col].neighbors.append(self.cells[row][col-1])
                if col < len(self.cells[row]) - 1:
                    self.cells[row][col].neighbors.append(self.cells[row][col+1])                    
                
        
        start = self.cells[-1][0]
        self.stack = [start]
        self.cur = start
        self.visited = set()
        self.visited.add(start)        
                
        arcade.run()
        arcade.start_render()
                    

    def draw_line(self, start_x, start_y, end_x, end_y):
          arcade.draw_line(start_x, start_y, end_x, end_y, arcade.color.WHITE, self.LINE_WIDTH)
    

    def on_draw(self):
    
        arcade.Window.clear(self)

        for row in range(len(self.cells)):
            for col in range(len(self.cells[row])):
                
                cur = self.cells[row][col]
                start_x = col * self.CELL_SIZE
                start_y = row * self.CELL_SIZE
                end_x = start_x + self.CELL_SIZE
                end_y = start_y + self.CELL_SIZE

                if row > 0 and not self.cells[row-1][col] in cur.real_neighbors:
                    self.draw_line(start_x, start_y, end_x, start_y)
                
                if col > 0 and not self.cells[row][col-1] in cur.real_neighbors:
                    self.draw_line(start_x, start_y, start_x, end_y)
        

        if self.stack: self.cur = self.stack[-1]
        arcade.draw_circle_filled(self.cur.col * self.CELL_SIZE + self.CELL_SIZE//2, self.cur.row * self.CELL_SIZE + self.CELL_SIZE//2, self.CELL_SIZE//3, arcade.color.GREEN)
                                     

    def on_update(self, delta_time):

        FPS = 1 / delta_time

        if self.stack:                 
            self.cur = self.stack[-1]            

            random.shuffle(self.cur.neighbors)
            has_neighbors = False
            for neighbor in self.cur.neighbors:
                if neighbor not in self.visited:
                    has_neighbors = True
                    self.visited.add(neighbor)
                    self.cur.real_neighbors.append(neighbor)
                    neighbor.real_neighbors.append(self.cur)
                    self.stack.append(neighbor)  
                    break # Add at most one neighbor to stack
            
            if not has_neighbors: # No new neighbors, so backtrack
                self.stack.pop() 
                        


if __name__ == "__main__":
    Main()