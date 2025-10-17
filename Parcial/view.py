from viewmodel import BibliotecaViewModel

class BibliotecaConsoleView:
    def __init__(self, vm: BibliotecaViewModel):
        self.vm = vm

    def mostrar_menu(self):
        print("")
        print("BIENVENIDO A LA BIBLIOTECA UNIVERSITARIA")
        print("Que desea hacer?")
        print("1) Registrarme")
        print("2) Ver libros")
        print("3) Registrar un nuevo libro")
        print("4) Salir")

    def ejecutar(self):
        while True:
            self.mostrar_menu()
            opcion = input("Seleccione una opción: ").strip()

            if opcion == "1":
                self.registrar_usuario()
            elif opcion == "2":
                self.ver_libros()
            elif opcion == "3":
                self.registrar_libro()
            elif opcion == "4":
                print("Saliendo")
                break
            else:
                print("Opción no válida.")

    def registrar_usuario(self):
        nombre = input("Ingrese su nombre: ").strip()
        mensaje = self.vm.registrar_usuario(nombre)
        print(mensaje)

    def ver_libros(self):
        categorias = self.vm.obtener_categorias()
        print("\nCategorías disponibles:")
        for i, cat in enumerate(categorias, start=1):
            print(f"{i}) {cat}")

        try:
            seleccion = int(input("Seleccione una categoría: "))
            genero = categorias[seleccion - 1]
            libros = self.vm.obtener_libros_por_categoria(genero)
            print(f"\nLibros de '{genero}':")
            if not libros:
                print(" — No hay libros en esta categoría.")
            else:
                for libro in libros:
                    print(f" • {libro.titulo}")
        except (ValueError, IndexError):
            print("Opción no válida.")

    def registrar_libro(self):
        titulo = input("Título del libro: ").strip()
        print("Seleccione el género:")
        generos = self.vm.obtener_categorias()
        for i, g in enumerate(generos, start=1):
            print(f"{i}) {g}")

        try:
            seleccion = int(input("Número del género: "))
            genero = generos[seleccion - 1]
            mensaje = self.vm.agregar_libro(titulo, genero)
            print(mensaje)
        except (ValueError, IndexError):
            print("Opción no válida.")