import re
import string
from database.model import DatabaseModel
from views.view import LoginView, RegisterView, InfoView
from tkinter import messagebox

class AppController:
    def __init__(self, root):
        self.model = DatabaseModel()
        self.root = root
        self.views = {}
        self.current_user = None
        self.show_login()

    def show_login(self):
        self.hide_all_views()
        self.root.deiconify()
        if 'login' not in self.views:
            self.views['login'] = LoginView(self.root, self)
        self.views['login'].pack()
        self.current_view = 'login'

    def show_register(self):
        self.hide_all_views()
        self.root.withdraw()
        if 'register' not in self.views:
            self.views['register'] = RegisterView(self.root, self)
        self.views['register'].deiconify()
        self.current_view = 'register'

    def show_info(self, username, password):
        self.hide_all_views()
        self.root.withdraw()
        data = self.model.get_user_info(username, password)
        if data:
            if 'info' not in self.views:
                self.views['info'] = InfoView(self.root, self)
            self.views['info'].deiconify()
            self.views['info'].populate_data(data)
            self.views['info'].load_image()  # Load image after window is visible
            self.current_view = 'info'
            self.current_user = (username, password)
        else:
            messagebox.showerror(message='Error al cargar información')

    def hide_all_views(self):
        for view in self.views.values():
            if hasattr(view, 'pack_forget'):
                view.pack_forget()
            elif hasattr(view, 'withdraw'):
                view.withdraw()

    def handle_login(self):
        username, password = self.views['login'].get_credentials()
        if self.model.login(username, password):
            self.show_info(username, password)
        else:
            self.views['login'].show_error('Usuario o Datos incorrectos')

    def handle_register(self):
        data = self.views['register'].get_form_data()
        # Validaciones
        try:
            nombrerz = data['nombre']
            apellidorz = data['apellido']
            edadrz = data['edad']
            fecharz = data['fecha_nac']
            dnirz = int(data['dni'])
            profesionrz = data['carrera']
            numerorz = data['celular']
            ciudadrz = data['ciudad']
            fecha_naciminetorz = fecharz.split('/')

            condicion = [
                len(nombrerz) > 2,
                len(apellidorz) > 2,
                len(str(dnirz)) == 8,
                len(fecha_naciminetorz) == 3,
                len(fecha_naciminetorz[0]) == 2,
                len(fecha_naciminetorz[1]) == 2,
                len(fecha_naciminetorz[-1]) == 4,
                len(profesionrz) > 3,
                len(numerorz) == 9,
                len(ciudadrz) > 3,
                int(fecha_naciminetorz[0]) < 32,
                int(fecha_naciminetorz[1]) < 13,
                int(fecha_naciminetorz[-1]) < 2026,
                dnirz > 0,
                nombrerz != '',
                apellidorz != '',
                edadrz != '',
                fecharz != '',
                profesionrz != '',
                numerorz != '',
                ciudadrz != '',
                nombrerz.strip() != ''
            ]

            if any(re.search(r'[a-zA-Z]', caracter) for caracter in (str(dnirz) + numerorz + edadrz)) or any(re.search(r'a-zA-Z', dat) for dat in fecha_naciminetorz):
                messagebox.showerror(message='Datos incorrectos')
                self.views['register'].clear_form()
                return
            for letra in [nombrerz, apellidorz, ciudadrz, profesionrz]:
                if any(a.isdigit() for a in letra):
                    messagebox.showerror(message='Puso un numero donde no se aceptan')
                    self.views['register'].clear_form()
                    return
                elif any(b in string.punctuation for b in letra):
                    messagebox.showerror(message='Signo de puntuacion no aceptados')
                    self.views['register'].clear_form()
                    return
            if all(condicion):
                if self.model.register(data):
                    messagebox.showinfo(message='Datos introducidos con exito')
                    self.views['register'].clear_form()
                    self.show_login()
                else:
                    messagebox.showerror(message='Usuario y contraseña ya registrados')
            else:
                messagebox.showerror(message='No se llenaron correctamente los datos')
                self.views['register'].clear_form()
        except Exception as a:
            messagebox.showerror(message=f'Datos incorrectos {a}')
            self.views['register'].clear_form()

    def handle_update(self):
        if self.current_user:
            updates = self.views['info'].get_updated_data()
            # Validaciones
            try:
                nombre = updates['Nombre']
                apellido = updates['Apellidos']
                profesion = updates['carrera']
                numero_str = updates['numero_celular']
                ciudad = updates['ciudad']

                if not numero_str.strip().isdigit() or len(numero_str) != 9:
                    messagebox.showerror(message='Numero de celular invalido')
                    return

                numero = int(numero_str)

                condicion = [
                    len(nombre) > 2,
                    len(apellido) > 2,
                    len(profesion) > 3,
                    len(str(numero)) == 9,
                    len(ciudad) > 3,
                    nombre != '',
                    apellido != '',
                    profesion != '',
                    ciudad != '',
                    nombre.strip() != '',
                ]

                if any(re.search(r'[a-zA-Z]', str(numero))):
                    messagebox.showerror(message='Datos incorrectos')
                    return
                for letra in [nombre, apellido, ciudad, profesion]:
                    if any(a.isdigit() for a in letra):
                        messagebox.showerror(message='Puso un numero donde no se aceptan')
                        return
                    elif any(b in string.punctuation for b in letra):
                        messagebox.showerror(message='Signo de puntuacion no aceptados')
                        return
                if all(condicion):
                    if self.model.update_user(self.current_user[0], self.current_user[1], updates):
                        messagebox.showinfo(message='Datos actualizados')
                    else:
                        messagebox.showerror(message='Error al actualizar')
                else:
                    messagebox.showerror(message='No se llenaron correctamente los datos')
            except Exception as a:
                messagebox.showerror(message=f'Datos incorrectos {a}')

    def close_all(self):
        for view in self.views.values():
            if view.winfo_exists():
                view.destroy()
        self.model.close_connection()
        self.root.destroy()