from models import Biblioteca, Usuario, Libro, FirebaseDB, RepositorioUsuarios
from typing import List

class BibliotecaViewModel:
    def __init__(self, cred_path: str, database_url: str):
        self.firebase = FirebaseDB(cred_path, database_url)
        self.biblioteca = Biblioteca(self.firebase)
        self.repos_usuarios = RepositorioUsuarios(self.firebase)
        self.usuario_actual = None 

    def registrar_usuario(self, nombre: str) -> str:
        usuario = Usuario(nombre)
        key = self.repos_usuarios.registrar_usuario(usuario)
        usuario.key = key
        self.usuario_actual = usuario
        return f"Usuario '{nombre}' registrado con ID: {key}"

    def obtener_categorias(self) -> List[str]:
        return ["Terror", "Romance", "Ciencia ficción"]

    def obtener_libros_por_categoria(self, genero: str) -> List[Libro]:
        libros = self.biblioteca.obtener_libros(genero)
        return libros

    def agregar_libro(self, titulo: str, genero: str) -> str:
        libro = Libro(titulo, genero)
        key = self.biblioteca.agregar_libro(libro)
        return f"Libro '{titulo}' agregado con clave: {key}"