from datetime import datetime

from utils import validate_data_types, validate_data_logic


def add_movie(
        current_movies: dict,
        title:          str,
        content_type:   str,
        genre:          list,
        year:           int,
        rating:         float,
        opinion:        str = ""
) -> bool:
    """
        Método para agregar peliculas/series al catologo de peliculas

        Args:
            current_movies: Diccionario de peliculas y series
            title:          Titulo
            content_type:   Tipo de contenido ("Serie" | "Pelicula")
            genre:          Lista de generos
            year:           Fecha de publicacion
            rating:         Rating del pelicula
            opinion:        Opinion del pelicula

        Returns:
            ``False`` si no se ha agregado porque ya existe una pelicula con ese titulo o
            alguno de los datos recibidos no es del tipo correcto.

            ``True`` si se ha agregado correctamente
    """

    try:
        required_fields = {
            "title": title,
            "content_type": content_type,
            "genre": genre,
            "year": year,
            "rating": rating
        }

        # Comprobar no nulos
        for key in required_fields:
            if required_fields[key] is None:
                raise TypeError(f"{key} no puede estar vacio")

        data = {
            "title": title,
            "content_type": content_type,
            "genre": genre,
            "year": year,
            "rating": rating,
            "opinion": opinion,
        }

        # Validar tipos
        validate_data_types(current_movies, data)

        # Sanear strings
        title = title.strip().capitalize()
        content_type = content_type.strip().capitalize()
        genre = [g.strip().capitalize() for g in genre]
        opinion = opinion.strip().capitalize() if isinstance(opinion, str) else ""

        # Validar logica de negocio
        validate_data_logic(current_movies, data, "CREATE")

    except (TypeError, ValueError) as e:
        print(f"[ERROR] Valor no valido. \n{e}\n")
        return False

    # Agregar al catalogo
    current_movies[title] = {
        "content_type": content_type,
        "genre":        genre,
        "year":         year,
        "rating":       rating,
        "opinion":      opinion
    }
    print(f"[INFO] {title} se ha agregado correctamente al catalogo")
    return True


def remove_movie(current_movies: dict, title: str) -> bool:

    try:
        if not isinstance(title, str) or not title.strip():
            raise TypeError("El titulo tiene que ser un string y no puede estar vacio")

        # Sanear espacios en blanco y capitalizar primera letra
        title = title.strip().capitalize()

        if not title in current_movies: return False

        # Eliminar del catalogo
        current_movies.pop(title)
        return True

    except TypeError as e:
        print(f"[ERROR] Valor no valido. \n{e}\n")
        return False


def search_movie(current_movies: dict, title: str):

    try:
        # Validación simple
        if not isinstance(title, str) or not title.strip():
            raise TypeError("El titulo tiene que ser un string y no puede estar vacio")

        # Sanear espacios en blanco y capitalizar primera letra
        title = title.strip().capitalize()

        # Buscar una película con ese título en el catálogo
        if title in current_movies:
            return current_movies[title]

        return "No encontrado"

    except TypeError as e:
        print(f"[ERROR] Valor no valido. \n{e}\n")


def update_rating(current_movies: dict, title: str, rating: float) -> bool:

    try:
        if not isinstance(title, str) or not title.strip():
            raise TypeError("El titulo tiene que ser un string y no puede estar vacio")

        # Sanear espacios en blanco y capitalizar primera letra
        title = title.strip().capitalize()

        # Validaciones
        validate_data_types(current_movies, {"title": title, "rating": rating})
        validate_data_logic(current_movies, {"title": title, "rating": rating}, "UPDATE")

        # Actualizar el ranking de esa película
        if title in current_movies:
            current_movies[title]["rating"] = rating

        return True

    except TypeError as e:
        print(f"[ERROR] Valor no valido. \n{e}\n")
        return False


def search_by_genre(current_movies: dict, genre: str) -> dict | None:

    try:
        if not isinstance(genre, str):
            raise TypeError("El genero tiene que ser un string y no puede estar vacio")

        # Sanear el str
        genre = genre.strip().capitalize()

        # Filtrar el diccionario y obtener los items con el genero que coincida
        movies = dict(
            filter(lambda movie: genre.lower() in [g.lower() for g in movie[1]["genre"]],current_movies.items())
        )

        # Devuelve un diccionario con todas las peliculas que contiene ese genero (cada pelicula contiene todos los pares clave valor )
        return movies
    except TypeError as e:
        print(f"[ERROR] Valor no valido. \n{e}\n")


def search_most_valuated(current_movies: dict, n: int):

    try:
        if not isinstance(n, int):
            raise TypeError("La cantidad de peliculas a buscar tiene que ser un entero")

        # Ordenar el diccionario por rating y obtener primeros n elementos en formato lista

        # Aquí no utilizo filter porque no le veo sentido, mejor convertir el diccionario a una lista de tuplas (titulo, rating)
        # y luego ordenar por rating descendente con sorted y limitar con slice
        movies = [
            (item[0], item[1]["rating"]) for item in sorted(
                current_movies.items(),
                key=lambda item: item[1]["rating"],
                reverse=True
            )[:n]
        ]

        # Devuelve una lista de tuplas (titulo, rating) de las primeras n peliculas con mejor rating
        return movies

    except TypeError as e:
        print(f"[ERROR] Valor no valido. \n{e}\n")