
import GenerateBoard as board
import GraphicVariables as image
import tkinter as tk
import numpy as np

class Game:
    GRID_COLS = 5
    GRID_ROWS = 5
    SIZE = 70
    SEP = 10
    NOTEPOS = {
        "1": (-25, -25),
        "2": (25, -25),
        "3": (-25, 25),
        "0": (25, 25),
    }

    def __init__(self, root):
        
        #start tkinter
        self.root = root
        self.root.title("Soul Harvest")
        self.root.geometry("1000x800")

        #start canvas
        self.canvas = tk.Canvas(root, bg="#FFFFFF")
        self.canvas.pack(fill="both", expand=True)
        self.canvas_width = 800
        self.canvas_height = 800

        #buttons
        self.notas_botones = {
            1: tk.Button(self.root, text="1", bg="white",
                         command=lambda: self._boton_click(1)),
            2: tk.Button(self.root, text="2", bg="white",
                         command=lambda: self._boton_click(2)),
            3: tk.Button(self.root, text="3", bg="white",
                         command=lambda: self._boton_click(3)),
            0: tk.Button(self.root, text="bomb", bg="white",
                         command=lambda: self._boton_click(0)),
        }
        self.btn_cancel = tk.Button(root, text='cancel', command=lambda: self._boton_click(None))

        #game variables
        self.game_won = False
        self.lvl_cnt = 1
        self.values = board.createBoard(str(self.lvl_cnt))
        self.board= self.values[0]
        self.switches = self.values[1]
        self.maxpoints= self.values[2]
        self.notation =self.values[3]
        self.maxlvl = self.values[4]
        self.points = 0
        self.cumulPoints= 0
        self.canPlay = True
        self.notas= False
        self.notas_tipo = None

        #game hints
        self.soul = image.Select("soul.jpg")
        self.canciller = image.Select("canciller.jpg")

        # game graphics:
        self.bomba = image.resize("canciller.jpg", self.SIZE, self.SIZE)

        self.rectangles = []

        self._calcular_tablero()
        self._calcular_pistas()
        self._render_board()
        self._pintar_hud()

        #control
        self.canvas.bind("<Button-1>", self.on_click)
        self.root.bind("<space>", self._notations)
        self.root.bind("r",self._reset)

    def _reset(self,event = None):
        self.canvas.delete("all")

        # reset estado
        self.points = 0
        self.cumulPoints = 0
        self.canPlay = True
        self.notas = False
        self.notas_tipo = None

        #regen board
        self.lvl_cnt = 1
        self.values = board.createBoard(str(self.lvl_cnt))
        self.board = self.values[0]
        self.switches = self.values[1]
        self.maxpoints = self.values[2]
        self.notation = self.values[3]
        for i, boton in self.notas_botones.items():
                boton.config(bg="white")
        self.rectangles.clear()

        #recalc board
        self._calcular_tablero()
        self._calcular_pistas()
        self._render_board()
        self._pintar_hud()

    def _calcular_tablero(self):
        grid_w = self.GRID_COLS * self.SIZE + (self.GRID_COLS - 1) * self.SEP
        grid_h = self.GRID_ROWS * self.SIZE + (self.GRID_ROWS - 1) * self.SEP

        self.offset_x = (self.canvas_width - grid_w) / 2
        self.offset_y = (self.canvas_height - grid_h) / 2

    def _calcular_pistas(self):
        board = self.board
        self.row_points = np.sum(board, axis=1)
        self.row_bombs = np.sum(board == 0, axis=1)
        self.col_points = np.sum(board, axis=0)
        self.col_bombs = np.sum(board == 0, axis=0)


    def _pintar_hud(self):

        #nivel
        self.level_text = self.canvas.create_text(
            self.offset_x * 2,
            self.offset_y / 2 - 50,
            text=f"Level: {self.lvl_cnt}",
            fill="black",
            font=("Times New Roman", 25)
        )
        #puntos
        self.score_text = self.canvas.create_text(
            self.offset_x * 2,
            self.offset_y / 2,
            text=f"SCORE: {self.points}",
            fill="black",
            font=("Times New Roman", 25)
        )

        #notas
        tablero_ancho = self.GRID_COLS * self.SIZE + (self.GRID_COLS - 1) * self.SEP
        x1 = self.offset_x + tablero_ancho + 135
        y1 = self.offset_y
        W= 200
        H= 400
        x2 = x1 + W
        y2 = y1 + H
        self.hint_text = self.canvas.create_text(
            x1+100,
            y1-25,
            text="Press Space\nToggle Notes",
            fill="black",
            font=("Times New Roman", 15)
        )
        bwitdh = W*0.7
        cx = (x1 + x2) / 2  # centro horizontal del panel
        self.extra_rect = self.canvas.create_rectangle(x1, y1, x2, y2, fill="grey", outline="black",tags="notas", state="hidden" if not self.notas else "normal")
        self.canvas.create_text((x1 + x2) / 2, y1 + 50 , text="Notas", fill="white", font=("Times New Roman", 20),tags="notas", state="hidden" if not self.notas else "normal")
        self.canvas.create_text((x1 + x2) / 2, y1 + 75 , text="Space: toggle", fill="white", font=("Times New Roman", 20),tags="notas",  state="hidden" if not self.notas else "normal")
        self.canvas.create_window(cx, y1 + 150, window=self.notas_botones[0],width=bwitdh, tags="notas", state="hidden" if not self.notas else "normal")
        self.canvas.create_window(cx, y1 + 200, window=self.notas_botones[1],width=bwitdh, tags="notas", state="hidden" if not self.notas else "normal")
        self.canvas.create_window(cx, y1 + 250, window=self.notas_botones[2],width=bwitdh, tags="notas", state="hidden" if not self.notas else "normal")
        self.canvas.create_window(cx, y1 + 300, window=self.notas_botones[3],width=bwitdh, tags="notas", state="hidden" if not self.notas else "normal")
        self.canvas.create_window(cx, y1 + H-15, window=self.btn_cancel,width=bwitdh, tags="notas", state="hidden" if not self.notas else "normal")

        self.fullpoints = self.canvas.create_text(
            x1+100,
            y1+450,
            text=f"Final Points={self.cumulPoints}",
            fill="black",
            font=("Times New Roman", 15)
        )



    def _calcular_centrado(self,i,j):

        x1 = self.offset_x + i * (self.SIZE + self.SEP)
        y1 = self.offset_y + j * (self.SIZE + self.SEP)
        x2 = x1 + self.SIZE
        y2 = y1 + self.SIZE

        cx = (x1 + x2) / 2
        cy = (y1 + y2) / 2

        return x1,y1,x2,y2,cx,cy

    def _render_board(self):
        for i in range(self.GRID_COLS):
            row_rects = []

            for j in range(self.GRID_ROWS):
                x1, y1, x2, y2, cx, cy = self._calcular_centrado(i, j)

                #pintar cuadrados
                rect = self.canvas.create_rectangle(x1, y1, x2, y2,tags="cell")
                row_rects.append(rect)

                cx = (x1 + x2) / 2
                cy = (y1 + y2) / 2

                #pintar numeros dentro de cuadrados si no pintar bomba
                if self.board[j][i] != 0:
                    self.canvas.create_text(
                        cx, cy,
                        text=str(self.board[j][i]),
                        fill="white",
                        font=("Times New Roman", 25)
                    )

            self.rectangles.append(row_rects)

            #render right variables
            y1 = self.offset_y +25 + i * (self.SIZE + self.SEP)
            y2 = y1 + 20

            #render down variables
            x1 = self.offset_x +35 + i * (self.SIZE + self.SEP)


            #renderscore right
            self.canvas.create_image(self.offset_x * 3.0, y1, image=self.soul, anchor="w")
            self.canvas.create_text(self.offset_x * 3.2, y1, text=f" : {str(self.row_points[i])}", fill="#000000", font=("Times New Roman", 15))
            self.canvas.create_image(self.offset_x * 3.0, y2, image=self.canciller, anchor="w")
            self.canvas.create_text(self.offset_x * 3.2, y2, text=f" : {str(self.row_bombs[i])}", fill="#000000", font=("Times New Roman", 15))

            #renderscore down
            self.canvas.create_image(x1,self.offset_y * 3.0, image=self.soul, anchor="n")
            self.canvas.create_text( x1,self.offset_y * 3.2, text=f"{str(self.col_points[i])}", fill="#000000", font=("Times New Roman", 15))
            self.canvas.create_image(x1, self.offset_y * 3.3, image=self.canciller, anchor="n")
            self.canvas.create_text(x1, self.offset_y * 3.5, text=f"{str(self.col_bombs[i])}", fill="#000000", font=("Times New Roman", 15))

    def on_click(self, event):

        if self.game_won:
            self._change_level()
            return

        for i in range(self.GRID_COLS):
            for j in range(self.GRID_ROWS):

                #coordeandas
                x1, y1, x2, y2, cx, cy = self._calcular_centrado(i, j)

                if not self.notas:
                  if x1 <= event.x <= x2 and y1 <= event.y <= y2 and self.canPlay:
                    for x in range(5):
                        tag = f"nota{i}{j}{x}"
                        self.canvas.delete(tag)

                    clicked_point= self.board[j][i]
                    self.canvas.itemconfig(self.rectangles[i][j], fill="black")
                    #count points
                    if self.switches[j][i] == 0:

                        if self.points == 0:
                         self.points += self.board[j][i]
                        else:
                            self.points *= self.board[j][i]

                        self.switches[j][i] = 1

                        # reveal bomb
                        if clicked_point == 0:
                            self._reveal_board()

                    self._update_score(clicked_point)
                    return
                else:
                    if x1 <= event.x <= x2 and y1 <= event.y <= y2 and self.canPlay:
                        nx, ny = self.NOTEPOS[str(self.notas_tipo)]
                        if self.notation[i][j][self.notas_tipo] ==4 and self.switches[j][i] == 0:
                            x1, y1, x2, y2, cx, cy = self._calcular_centrado(i, j)
                            self.notation[i][j][self.notas_tipo] = self.notas_tipo
                            tag = f"nota{i}{j}{self.notas_tipo}"
                            self.canvas.create_text(
                                cx+nx, cy+ny,
                                text=self.notas_tipo,
                                fill="red",
                                font=("Times New Roman", 15),
                                tags=tag
                            )
                            return
                        else:
                            self.notation[i][j][self.notas_tipo] = 4
                            tag = f"nota{i}{j}{self.notas_tipo}"
                            self.canvas.delete(tag)
                            return


    def _reveal_board(self):
        self.canvas.itemconfig("cell", fill="black")

        for i in range(self.GRID_COLS):
            for j in range(self.GRID_ROWS):

                x1, y1, x2, y2, cx, cy = self._calcular_centrado(i, j)

                for x in range(5):
                 tag = f"nota{i}{j}{x}"
                 self.canvas.delete(tag)

                if self.board[j][i] == 0:
                    self.canvas.itemconfig(self.rectangles[i][j], state="hidden")
                    self.canvas.create_image(cx, cy, image=self.bomba)


    def _update_score(self, clicked_point):

        if clicked_point !=0:
            self.canvas.itemconfig(
                self.score_text,
                text=f"SCORE: {self.points}"
            )
        else:
            self.canPlay = False
            # reinicio
            self.restart_text = self.canvas.create_text(
                self.offset_x * 2,
                self.offset_y / 2 + 50,
                text="R= Restart",
                fill="black",
                font=("Times New Roman", 25)
            )
            #lost
            self.canvas.itemconfig(
                self.score_text,
                text="Game Over"
            )

        #win
        if self.points == self.maxpoints:

            self.cumulPoints += self.points
            self.canvas.itemconfig(
                self.fullpoints,
                text=f"Final Points={self.cumulPoints}",
            )

            self._reveal_board()
            self.game_won = True
            self.restart_text = self.canvas.create_text(
                self.offset_x * 2,
                self.offset_y / 2 + 50,
                text="Win, click for next level",
                fill="black",
                font=("Times New Roman", 25)
            )
    def _notations(self,event):
        self.notas = not self.notas
        self.canvas.itemconfig("notas", state="hidden" if not self.notas else "normal")
        self.canvas.itemconfig("cell",outline="red" if self.notas else "black")

    def _boton_click(self, valor):
        self.notas_tipo = valor

        if valor is None:

            self.notas = not self.notas
            self.canvas.itemconfig("notas", state="hidden")
            self.canvas.itemconfig("cell", outline="black")


        for i, boton in self.notas_botones.items():
            if i == valor:
                boton.config(bg="red")
            else:
                boton.config(bg="white")

    def _change_level(self):

        #do we continue?
        if self.lvl_cnt == self.maxlvl +1:
            self.canPlay = False
            self.canvas.itemconfig(
                self.restart_text,
                text="End game, press R"
            )
            return
        else:
            self.lvl_cnt += 1

        self.canvas.delete("all")


        # reset estado
        self.points = 0
        self.canPlay = True
        self.notas = False
        self.notas_tipo = None

        #regen board
        for i, boton in self.notas_botones.items():
                boton.config(bg="white")
        self.game_won = False
        self.values = board.createBoard(str(self.lvl_cnt))
        self.board = self.values[0]
        self.switches = self.values[1]
        self.maxpoints = self.values[2]
        self.notation = self.values[3]
        self.maxlvl = self.values[4]
        self.rectangles.clear()

        #recalc board
        self._calcular_tablero()
        self._calcular_pistas()
        self._render_board()
        self._pintar_hud()

if __name__ == "__main__":
    root = tk.Tk()
    Game(root)
    root.mainloop()