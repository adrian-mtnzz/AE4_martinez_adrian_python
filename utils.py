from datetime import datetime


def validate_data_types(current_movies: dict, data: dict):

    # Catalogo actual
    if not isinstance(current_movies, dict):
        raise TypeError("El catálogo tiene que ser un diccionario")

    # Datos de la pelicula / serie
    if not isinstance(data, dict):
        raise TypeError("Los datos tiene que venir en un diccionario")

    # Titulo
    if not "title" in data or not isinstance(data["title"], str) or not data["title"].strip():
        raise TypeError("El título debe ser un string y no puede estar vacío")

    # Tipo de contenido
    if not "content_type" in data or not isinstance(data["content_type"], str) or not data["content_type"].strip():
        raise TypeError("El tipo debe ser un string")

    # Genero
    if "genre" in data:

        # Tipo Lista
        if not isinstance(data["genre"], list):
            raise TypeError("El género debe ser una lista")

        # Elementos lista tipo str
        if not all(isinstance(g, str) and g.strip() for g in data["genre"]):
            raise TypeError("Todos los géneros deben ser strings y no pueden estar vacíos")

    # Fecha publicacion
    if "year" in data and not isinstance(data["year"], int):
        raise TypeError("El año debe ser un entero")

    # Valoracion
    if "rating" in data and not isinstance(data["rating"], float):
        raise TypeError("La valoración debe ser un float")

    # Comentario
    # Por si se decide pasar por argumento como None explicitamente
    if "opinion" in data:
        if data["opinion"] is None:
            data["opinion"] = ""

        if not isinstance(data["opinion"], str):
            raise TypeError("El comentario debe ser un string")


def validate_data_logic(current_movies:dict, data:dict, op:str):

    # Operacion a realizar (CRUD)
    if not isinstance(op, str) or op.upper() not in ["CREATE", "READ", "UPDATE", "DELETE"]:
        raise TypeError("La operación tiene que ser un string y correspender a una operación CRUD")

    # Titulo no repetido
    if op.upper() in ("CREATE", "UPDATE"):
        if data["title"] in current_movies:
            raise ValueError(f"El titulo {data['title']} ya existe")

    if op.upper() == "DELETE":
        if data["title"] not in current_movies:
            raise ValueError(f"El titulo {data['title']} no existe")

    # Tipo de contenido (Serie || Pelicula)
    if "content_type" in data:
        data["content_type"] = data["content_type"].strip().capitalize()

        if data["content_type"] not in ["Serie", "Pelicula"]:
            raise ValueError(f"El tipo de contenido solo puede ser 'Serie' o 'Película'")

    # Año con sentido logico
    if "year" in data and not 1890 < data["year"] <= datetime.now().year:
        raise ValueError(f"El año de publicación no es válido debe estar entre 1890 y el año actual")

    # Valoracion entre rango (1-10)
    if "rating" in data and not 0 <= data["rating"] <= 10:
        raise ValueError(f"La valoración solo puede estar entre 0 y 10")


def validate_title(current_movies:dict, title:str):
    if not isinstance(current_movies, dict):
        raise TypeError("El catálogo tiene que ser un diccionario")

    if not isinstance(title, str) or not title.strip():
        raise TypeError("El título debe ser un string y no puede estar vacío")

    if title in current_movies:
        raise ValueError(f"El titulo {title} ya existe")


def validate_content_type(content_type:str):

    if not isinstance(content_type, str) or not content_type.strip():
        raise TypeError("El típo de contenido debe ser un string y no puede estar vacío")


def validate_genre(genre:list):
    # Tipo Lista
    if not isinstance(genre, list):
        raise TypeError("El género debe ser una lista")

    # Elementos lista tipo str
    if not all(isinstance(g, str) and g.strip() for g in genre):
        raise TypeError("Todos los géneros deben ser strings y no pueden estar vacíos")


def validate_year(year:int):
    if not isinstance(year, int):
        raise TypeError("El año debe ser un entero")


def validate_rating(rating:float):
    if not isinstance(rating, float):
        raise TypeError("La valoración debe ser un float")


def scan_string(message: str) -> str:
    """
    Pide una entrada por teclado y la almacena como str.
    :param message: Mensaje mostrado
    :return: str con el valor de la entrada por teclado
    """

    # Bucle para pedir entradas hasta que una sea valida
    while True:
        try:
            # Captura la entrada y remueve espacios en blanco al principio y final
            input_str = input(message).strip()

            # Valida que tenga una longitud minima
            if not input_str or len(input_str) < 4:
                raise ValueError
            break

        except ValueError:
            print(f"El texto debe tener al menos 4 caracteres")

    return input_str

def scan_list_string(message: str) -> list:
    """
    Pide entradas por teclado y la almacena como str dentro de una lista.
    :param message: Mensaje mostrado
    :return: list con los valores de las entradas por teclado
    """

    list_str = []
    # Bucle para pedir entradas (vacia para salir)
    while True:
        try:
            # Captura la entrada, remueve espacios en blanco al principio y final
            item = input(message).strip()

            # Salir si la entrada esta vacia
            if item == "":

                # Valida que la lista no este vacia
                if not list_str: raise ValueError("La lista no puede estar vacia")
                break

            # Valida que el string tenga una longitud minima
            if len(item) < 4:
                print("El texto debe tener al menos 4 caracteres")
                continue

            # Agrega la entrada a la lista
            list_str.append(item)

        except ValueError as e:
            print(e)

    return list_str


def scan_int(message: str) -> int:
    """
    Funcion para pedir entrada por teclado y validar que sea un numero entero.
    Si el valor paso el filtro entonces devuelve ese numero entero
    """
    # Bucle para pedir la entrada hasta que sea valida
    while True:
        try:
            # Captura la entrada, remueve espacios en blanco al principio y final
            # y hace la conversion a integer
            return int(input(message).strip())

        # Captura el ValueError e informa al usuario antes de pedir de nuevo la entrada
        except ValueError:
            print(f"El valor introducido no es valido, debe ser un entero mayor que 0")


def scan_int_range(message: str, min_val: int, max_val: int) -> int:
    """
    Solicita al usuario un numero entero por teclado y valida que se encuentre
    dentro del rango especificado.

    El proceso se repite hasta que el usuario introduce un valor valido.

    :param message: Mensaje mostrado al usuario para solicitar la entrada
    :param min_val: Valor minimo permitido (incluido)
    :param max_val: Valor maximo permitido (incluido)
    :return: Numero entero valido dentro del rango indicado
    """
    while True:

        try:
            # Captura la entrada, remueve espacios en blanco al principio y final
            # y hace la conversion a integer
            valor = int(input(message).strip())

            # Comprueba que el valor se encuentre dentro del rango y lo devuelve.
            if min_val <= valor <= max_val : return valor
            # Si no se encuentra dentro del rango lanza un ValueError
            raise ValueError()

        # Captura el ValueError e informa al usuario antes de pedir de nuevo la entrada
        except ValueError:
            print(f"El valor introducido no es valido, debes introducir un numero entre {min_val} y {max_val}")


def scan_float_range(message: str, min_val: float = 0, max_val: float = 10) -> float:
    """
    Solicita al usuario un numero decimal y valida que sea mayor o igual
    al valor minimo indicado.

    El numero devuelto se redondea a dos decimales.

    :param message: Mensaje mostrado al usuario
    :param min_val: Valor minimo permitido (por defecto 0)
    :param max_val: Valor mayor permitido (por defecto 10)
    :return: Numero decimal válido con dos decimales
    """
    while True :

        try :
            # Captura la entrada, remueve espacios en blanco al principio y final
            # y hace la conversion a float, finalmente redondea a 2 decimales
            valor = round(float(input(message).strip()), 2)

            # Comprueba que es mayor o igual que 0, si es asi lo devuelve si no lanza un ValueError
            if  min_val <= valor <= max_val : return valor
            raise ValueError()

        # Captura el ValueError e informa al usuario antes de pedir de nuevo la entrada
        except ValueError:
            print(f"El valor introducido no es valido, debe ser un decimal entre {min_val} y {max_val}\n")

