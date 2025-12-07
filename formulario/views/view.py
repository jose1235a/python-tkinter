import os
from tkinter import Frame, Label, Entry, Button, Toplevel, messagebox, filedialog, StringVar
from PIL import Image, ImageTk

class LoginView(Frame):
    def __init__(self, master, controller):
        super().__init__(master, width=600, height=600, bg='pale green', bd=2, highlightthickness=5, highlightbackground='aquamarine')
        self.master = master
        self.controller = controller
        self.create_widgets()

    def create_widgets(self):
        # Imagen de fondo
        try:
            imag = Image.open("C:\\Users\\José\\Documents\\python visual\\fondo.jpg")
            imang = imag.resize((200, 200), Image.Resampling.LANCZOS)
            img = ImageTk.PhotoImage(imang)
            lbl = Label(self, image=img)
            lbl.place(x=200, y=30)
            lbl.image = img
        except:
            pass

        Label(self, text='Ingrese su usuario:', bg='sky blue', width=28, anchor="w").place(y=248, x=200)
        self.username_entry = Entry(self, bg='sky blue', width=33, relief='flat')
        self.username_entry.place(y=269, x=200)

        Label(self, text='Ingrese su contraseña', width=28, anchor='w', bg='sky blue').place(y=320, x=200)
        self.password_entry = Entry(self, bg='sky blue', width=33, relief='flat', show='*')
        self.password_entry.place(x=200, y=340)

        Label(self, text='INICIO DE SESION', font=('Comic Sans MS', 10), bg='pale green').place(x=235, y=1)

        # Botones
        Button(self, text='Cerrar', height=2, width=15, bg='light sky blue', font=('Courier', 8), command=self.master.destroy).place(x=50, y=490)
        Button(self, text='Registrarse', bg='light sky blue', height=2, width=15, font=('Courier', 8), command=self.controller.show_register).place(x=245, y=490)
        Button(self, text='Confirmar', bg='light sky blue', height=2, width=15, font=('Courier', 8), command=self.controller.handle_login).place(x=435, y=490)

    def get_credentials(self):
        return self.username_entry.get(), self.password_entry.get()

    def show_error(self, message):
        messagebox.showerror(message=message)

class RegisterView(Toplevel):
    def __init__(self, master, controller):
        super().__init__(master)
        self.controller = controller
        self.title('Registrar')
        self.iconbitmap("C:\\Users\\José\\Documents\\python visual\\gapryong.ico")
        self.geometry('600x600+470+120')
        self.configure(bd=2, highlightthickness=5, highlightbackground='blue', background='sky blue')
        self.protocol("WM_DELETE_WINDOW", self.controller.close_all)
        self.create_widgets()
        self.imagen_path = ''

    def create_widgets(self):
        Label(self, text='INGRESE SUS DATOS', bg='green yellow', font=('Times New Roman', 10)).place(x=220, y=10)

        Label(self, text='Nombres:', bg='spring green').place(x=90, y=80)
        self.nombre_entry = Entry(self)
        self.nombre_entry.place(x=90, y=105)

        Label(self, text='Apellidos:', bg='spring green').place(x=370, y=80)
        self.apellido_entry = Entry(self)
        self.apellido_entry.place(x=370, y=105)

        Label(self, text='Edad:', bg='spring green').place(x=90, y=140)
        self.edad_entry = Entry(self)
        self.edad_entry.place(x=90, y=165)

        Label(self, text='Fecha de nacimiento:', bg='spring green').place(x=370, y=140)
        self.fecha_entry = Entry(self)
        self.fecha_entry.place(x=370, y=165)

        Label(self, text='Numero de DNI:', bg='spring green').place(x=90, y=200)
        self.dni_entry = Entry(self)
        self.dni_entry.place(x=90, y=225)

        Label(self, text='Profesion:', bg='spring green').place(x=370, y=200)
        self.carrera_entry = Entry(self)
        self.carrera_entry.place(x=370, y=225)

        Label(self, text='Numero de celular:', bg='spring green').place(x=90, y=260)
        self.celular_entry = Entry(self)
        self.celular_entry.place(x=90, y=285)

        Label(self, text='ciudad:', bg='spring green').place(x=370, y=260)
        self.ciudad_entry = Entry(self)
        self.ciudad_entry.place(x=370, y=285)

        Label(self, text='Usuario', bg='spring green').place(x=230, y=140)
        self.usuario_entry = Entry(self)
        self.usuario_entry.place(x=230, y=165)

        Label(self, text='Contraseña', bg='spring green').place(x=230, y=200)
        self.contraseña_entry = Entry(self, show='*')
        self.contraseña_entry.place(x=230, y=225)

        # Frame para imagen
        self.image_frame = Frame(self, width=250, height=175, bd=2, highlightbackground='green', highlightthickness=5)
        self.image_frame.place(x=160, y=350)

        # Botones
        self.image_button = Button(self, text='Escoga una imagen', command=self.choose_image, bg='spring green')
        self.image_button.place(x=228, y=320)
        Button(self, text='Regresar', height=2, width=15, command=self.controller.show_login, bg='spring green').place(x=75, y=540)
        Button(self, text='Salir', height=2, width=15, command=self.controller.close_all, bg='spring green').place(x=238, y=540)
        Button(self, text='Confirmar', height=2, width=15, command=self.controller.handle_register, bg='spring green').place(x=400, y=540)

    def choose_image(self):
        self.image_button.config(bg='cyan2')
        archivo = filedialog.askopenfilename(filetypes=[("Archivos de imagen", "*.jpg;*.jpeg;*.png;*.bmp")])
        if archivo:
            try:
                archi = Image.open(archivo)
                archi = archi.resize((240, 160), Image.Resampling.LANCZOS)
                archi_tk = ImageTk.PhotoImage(archi)
                if hasattr(self, 'image_label'):
                    self.image_label.config(image=archi_tk)
                else:
                    self.image_label = Label(self.image_frame, image=archi_tk)
                    self.image_label.pack()
                self.image_label.image = archi_tk
                self.imagen_path = archivo
            except Exception as e:
                messagebox.showerror(message=f'Error con la imagen: {e}')
        self.image_button.config(bg='spring green')

    def get_form_data(self):
        return {
            'dni': self.dni_entry.get(),
            'nombre': self.nombre_entry.get(),
            'apellido': self.apellido_entry.get(),
            'edad': self.edad_entry.get(),
            'fecha_nac': self.fecha_entry.get(),
            'carrera': self.carrera_entry.get(),
            'celular': self.celular_entry.get(),
            'ciudad': self.ciudad_entry.get(),
            'usuario': self.usuario_entry.get(),
            'contraseña': self.contraseña_entry.get(),
            'ruta': self.imagen_path
        }

    def clear_form(self):
        self.nombre_entry.delete(0, 'end')
        self.apellido_entry.delete(0, 'end')
        self.edad_entry.delete(0, 'end')
        self.fecha_entry.delete(0, 'end')
        self.dni_entry.delete(0, 'end')
        self.carrera_entry.delete(0, 'end')
        self.celular_entry.delete(0, 'end')
        self.ciudad_entry.delete(0, 'end')
        self.usuario_entry.delete(0, 'end')
        self.contraseña_entry.delete(0, 'end')
        self.imagen_path = ''
        if hasattr(self, 'image_label'):
            self.image_label.config(image=None)

class InfoView(Toplevel):
    def __init__(self, master, controller):
        super().__init__(master)
        self.controller = controller
        self.title('Informacion')
        self.iconbitmap("C:\\Users\\José\\Documents\\python visual\\gapryong.ico")
        self.geometry('600x600+470+120')
        self.configure(bd=2, relief="ridge", highlightthickness=3, bg='pale green', highlightbackground='lawn green')
        self.protocol("WM_DELETE_WINDOW", self.controller.close_all)
        self.create_widgets()
        self.edit_mode = False
        self.imagen_path = ''

    def create_widgets(self):
        Label(self, text='INFORMACION', font=('Times New Roman', 10), bg='tomato').place(x=238, y=10)

        Label(self, text='Nombres:', bg='tomato').place(x=100, y=80)
        self.nombre_var = StringVar()
        self.nombre_entry = Entry(self, textvariable=self.nombre_var, state='disabled')
        self.nombre_entry.place(x=100, y=105)

        Label(self, text='Apellidos:', bg='tomato').place(x=360, y=80)
        self.apellido_var = StringVar()
        self.apellido_entry = Entry(self, textvariable=self.apellido_var, state='disabled')
        self.apellido_entry.place(x=360, y=105)

        Label(self, text='Edad:', bg='tomato').place(x=100, y=140)
        self.edad_var = StringVar()
        self.edad_entry = Entry(self, textvariable=self.edad_var, state='disabled')
        self.edad_entry.place(x=100, y=165)

        Label(self, text='Fecha de nacimiento:', bg='tomato').place(x=360, y=140)
        self.fecha_var = StringVar()
        self.fecha_entry = Entry(self, textvariable=self.fecha_var, state='disabled')
        self.fecha_entry.place(x=360, y=165)

        Label(self, text='Numero de DNI:', bg='tomato').place(x=100, y=200)
        self.dni_var = StringVar()
        self.dni_entry = Entry(self, textvariable=self.dni_var, state='disabled')
        self.dni_entry.place(x=100, y=225)

        Label(self, text='Profesion:', bg='tomato').place(x=360, y=200)
        self.carrera_var = StringVar()
        self.carrera_entry = Entry(self, textvariable=self.carrera_var, state='disabled')
        self.carrera_entry.place(x=360, y=225)

        Label(self, text='Numero de celular:', bg='tomato').place(x=100, y=260)
        self.celular_var = StringVar()
        self.celular_entry = Entry(self, textvariable=self.celular_var, state='disabled')
        self.celular_entry.place(x=100, y=285)

        Label(self, text='ciudad:', bg='tomato').place(x=360, y=260)
        self.ciudad_var = StringVar()
        self.ciudad_entry = Entry(self, textvariable=self.ciudad_var, state='disabled')
        self.ciudad_entry.place(x=360, y=285)

        # Imagen
        self.image_button = Button(self, text='Escoga una imagen', command=self.choose_image, state='disabled', bg='gold')
        self.image_button.place(x=228, y=320)
        self.image_frame = Frame(self, width=250, height=175, bd=2, highlightbackground='green', highlightthickness=5)
        self.image_frame.place(x=160, y=350)

        # Botones
        Button(self, text='Regresar', height=2, width=10, command=self.controller.show_login, bg='gold').place(x=60, y=535)
        Button(self, text='Modificar', height=2, width=10, command=self.toggle_edit, bg='gold').place(x=190, y=535)
        Button(self, text='Salir', height=2, width=10, command=self.controller.close_all, bg='gold').place(x=450, y=535)
        self.confirm_button = Button(self, text='Confirmar', height=2, width=10, command=self.controller.handle_update, state='disabled', bg='gold')
        self.confirm_button.place(x=320, y=535)

    def populate_data(self, data):
        if data:
            self.dni_var.set(data['dni'] if data['dni'] is not None else '')
            self.nombre_var.set(data['nombre'] if data['nombre'] is not None else '')
            self.apellido_var.set(data['apellido'] if data['apellido'] is not None else '')
            self.edad_var.set(data['edad'] if data['edad'] is not None else '')
            self.fecha_var.set(data['fecha_nac'] if data['fecha_nac'] is not None else '')
            self.carrera_var.set(data['carrera'] if data['carrera'] is not None else '')
            self.celular_var.set(data['celular'] if data['celular'] is not None else '')
            self.ciudad_var.set(data['ciudad'] if data['ciudad'] is not None else '')
            self.imagen_path = data.get('ruta', '')
            # load_image will be called after deiconify

    def load_image(self):
        if self.imagen_path:
            try:
                imagen = Image.open(self.imagen_path)
                imagen = imagen.resize((240, 160), Image.Resampling.LANCZOS)
                image_tk = ImageTk.PhotoImage(imagen)
                if hasattr(self, 'image_label'):
                    self.image_label.config(image=image_tk)
                else:
                    self.image_label = Label(self.image_frame, image=image_tk, width=250, height=170)
                    self.image_label.pack()
                self.image_label.image = image_tk
                self.image_frame.update()
            except Exception as e:
                # If error, leave blank
                pass
        else:
            # No image
            pass

    def choose_image(self):
        self.image_button.config(bg='orange')
        archivo = filedialog.askopenfilename(filetypes=[("Archivos de imagen", "*.jpg;*.jpeg;*.png;*.bmp")])
        if hasattr(self, 'image_label'):
            self.image_label.config(image=None)
        if archivo:
            try:
                archi = Image.open(archivo)
                archi = archi.resize((240, 160), Image.Resampling.LANCZOS)
                archi_tk = ImageTk.PhotoImage(archi)
                if hasattr(self, 'image_label'):
                    self.image_label.config(image=archi_tk)
                else:
                    self.image_label = Label(self.image_frame, image=archi_tk)
                    self.image_label.pack()
                self.image_label.image = archi_tk
                self.imagen_path = archivo
            except Exception as e:
                messagebox.showerror(message=f'Error con la imagen: {e}')
        self.image_button.config(bg='gold')

    def toggle_edit(self):
        self.edit_mode = not self.edit_mode
        state = 'normal' if self.edit_mode else 'disabled'
        self.nombre_entry.config(state=state)
        self.apellido_entry.config(state=state)
        self.carrera_entry.config(state=state)
        self.celular_entry.config(state=state)
        self.ciudad_entry.config(state=state)
        self.image_button.config(state='normal' if self.edit_mode else 'disabled')
        self.confirm_button.config(state='normal' if self.edit_mode else 'disabled')

    def get_updated_data(self):
        nombre = str(self.nombre_var.get()) or ''
        apellido = str(self.apellido_var.get()) or ''
        carrera = str(self.carrera_var.get()) or ''
        celular = str(self.celular_var.get()) or ''
        ciudad = str(self.ciudad_var.get()) or ''
        return {
            'Nombre': nombre,
            'Apellidos': apellido,
            'carrera': carrera,
            'numero_celular': celular,
            'ciudad': ciudad,
            'ruta': self.imagen_path
        }