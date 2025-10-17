import firebase_admin
from firebase_admin import credentials, db
from typing import List, Optional

class FirebaseDB:
    def __init__(self, cred_path: str, database_url: str):
        cred = credentials.Certificate(cred_path)
        try:
            firebase_admin.initialize_app(cred, {
                'databaseURL': database_url
            })
        except ValueError:
            pass

    def ref(self, path: str):
        return db.reference(path)


class Libro:
    def __init__(self, titulo: str, genero: str, key: Optional[str] = None):
        self.titulo = titulo
        self.genero = genero
        self.key = key

    def to_dict(self):
        return {
            'titulo': self.titulo,
            'genero': self.genero
        }

    @classmethod
    def from_dict(cls, data: dict, key: str):
        return cls(titulo=data.get('titulo',''), genero=data.get('genero',''), key=key)


class Usuario:
    def __init__(self, nombre: str, key: Optional[str] = None):
        self.nombre = nombre
        self.key = key

    def to_dict(self):
        return {'nombre': self.nombre}

    @classmethod
    def from_dict(cls, data: dict, key: str):
        return cls(nombre=data.get('nombre',''), key=key)


class Biblioteca:
    def __init__(self, firebase: FirebaseDB):
        self.firebase = firebase
        self.libros_ref = firebase.ref('biblioteca/libros')

    def obtener_libros(self, genero: str) -> List[Libro]:
        gen_ref = self.libros_ref.child(genero)
        snapshot = gen_ref.get()
        libros = []
        if snapshot:
            for key, data in snapshot.items():
                libro = Libro.from_dict(data, key)
                libros.append(libro)
        return libros

    def agregar_libro(self, libro: Libro) -> str:
        gen_ref = self.libros_ref.child(libro.genero)
        new_ref = gen_ref.push(libro.to_dict())
        return new_ref.key


class RepositorioUsuarios:
    def __init__(self, firebase: FirebaseDB):
        self.firebase = firebase
        self.usuarios_ref = firebase.ref('biblioteca/usuarios')

    def registrar_usuario(self, usuario: Usuario) -> str:
        new_ref = self.usuarios_ref.push(usuario.to_dict())
        return new_ref.key

    def obtener_usuarios(self) -> List[Usuario]:
        snapshot = self.usuarios_ref.get()
        usuarios = []
        if snapshot:
            for key, data in snapshot.items():
                u = Usuario.from_dict(data, key)
                usuarios.append(u)
        return usuarios