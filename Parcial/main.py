from view import BibliotecaConsoleView
from viewmodel import BibliotecaViewModel

def main():

    cred_path = "C:/Users/USUARIO/OneDrive/Documentos/Parcial/parcial-11a5e-firebase-adminsdk-fbsvc-5641abf5f5.json"
    database_url = "https://parcial-11a5e-default-rtdb.firebaseio.com/"

    vm = BibliotecaViewModel(cred_path, database_url)
    vista = BibliotecaConsoleView(vm)
    vista.ejecutar()

if __name__ == "__main__":
    main()