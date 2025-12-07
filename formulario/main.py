from controllers.controller import AppController
from tkinter import Tk

def main():
    root = Tk()
    root.geometry('600x600+470+120')
    root.iconbitmap("C:\\Users\\José\\Documents\\python visual\\gapryong.ico")
    root.title('Iniciar Sesion')

    app = AppController(root)
    root.protocol("WM_DELETE_WINDOW", app.close_all)
    root.mainloop()

if __name__ == '__main__':
    main()