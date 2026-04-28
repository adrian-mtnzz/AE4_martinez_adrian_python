from series import *
from utils import *

movies_catalog = {}

while True:
    print("""\n\n
====================================
               MENU
====================================

1. Ver todas las series/peliculas
2. Agregar una nueva entrada
3. Eliminar una entrada
4. Buscar por titulo
5. Filtrar por genero
6. Mostrar mejores series/peliculas
7. Salir                           """)

    # Pedir al usuario un numero entero entre 1 y 7
    option = scan_int_range("\nIntroduce la opcion a realizar: ", 1, 7)
    print()
    match option:
        case 1:
            # Mostrar todas las series / peliculas
            print(
            "\n==============================================\n"+
            "+       CATALOGO DE SERIES / PELICULAS       +\n"+
            "==============================================\n"
            )
            for k, v in movies_catalog.items():
                print(f"{k}: {v}")

        case 2:
            #  Agregar una nueva entrada al catalago
            try:
                # Pedir título y validar
                title = scan_string("Introduce el titulo: ").capitalize()
                validate_title(movies_catalog, title)

                # Pedir resto datos (internamente se hace validacion de tipos)
                content_type = scan_string("Introduce el tipo contenido (Serie / Pelicula): ").capitalize()
                genre =  scan_list_string("Introduce el genero: ")
                year = scan_int("Introduce el año de publicacion: ")
                rating = scan_float_range("Introduce la valoracion: ", 0, 10)
                opinion = input("Introduce un comentario: ")
                opinion = opinion.strip().capitalize() if opinion and opinion.strip() else ""

                # Realizar validaciones (esto es simbolico de cara a buenas practicas pero ya vienen validados)
                validate_content_type(content_type)
                validate_genre(genre)
                validate_year(year)
                validate_rating(rating)
                # Las validacionse de logica de negocio se hacen internamente en el metodo de Series

                # Agregar al catalogo
                if add_movie(movies_catalog, title, content_type, genre, year, rating, opinion):
                    print(f"{title} se ha agregado correctamente.")
                else:
                    print(f"{title} no se ha agregado al catalogo.")

            except (TypeError, ValueError) as e:
                print(f"[ERROR] No se ha podido agregar la nueva entrada. \n{e}\n")

        case 3:
            # Eliminar una entrada del catalago
            try:
                # Pedir título y validar
                title = scan_string("Introduce el titulo: ").capitalize()

                # Eliminar pelicula
                if remove_movie(movies_catalog, title):
                    print(f"{title} se ha eliminado correctamente.")
                else:
                    print(f"{title} no se ha eliminado del catalogo porque no existe.")

            except (TypeError, ValueError) as e:
                print(f"[ERROR] No se ha eliminar la entrada. \n{e}\n")

        case 4:
            # Buscar por titulo
            try:
                # Pedir título y validar
                title = scan_string("Introduce el titulo: ").capitalize()
                if not isinstance(title, str) or not title.strip():
                    raise TypeError("El título debe ser un string y no puede estar vacío")

                # Buscar pelicula
                movie = search_movie(movies_catalog, title)

                # Mostrar la pelicula o no encontrado
                if isinstance(movie, str): print(movie)
                else:
                    print(f"{title}: {{")
                    for k, v in movie.items():
                        print(f"\t{k}: {v}")
                    print("}")

            except (TypeError, ValueError) as e:
                print(f"[ERROR] No se ha podido buscar la pelicula. \n{e}\n")

        case 5:
            # Filtrar por genero
            try:
                # Pedir genero y validar
                genre = scan_string("Introduce el genero: ").capitalize()
                if not genre.strip():
                    raise TypeError("El genero no puede estar vacío")

                # Obtener peliculas
                movies = search_by_genre(movies_catalog, genre)
                if not movies:
                    print("No se ha encontrado ninguna pelicula con ese genero.")
                else:
                    # Mostrar diccionario peliculas
                    for k, v in movies.items():
                        print(f"\t{k}: {v}")

            except (TypeError, ValueError) as e:
                print(f"[ERROR] No se ha podido buscar peliculas por genero. \n{e}\n")

        case 6:
            # Mostrar mejores series / peliculas
            try:
                # Capturar entrada
                amount = scan_int("Introduce la cantidad de peliculas: ")
                # Obtener mejores
                movies = search_most_valuated(movies_catalog, amount)

                print(
                    f"\n            Ranking {amount} mejores\n"       +
                    "-------------------------------------------------"
                )

                # Iterar lista y mostrar pelicula y valoracion
                idx=1
                if len(movies) > 0:
                    for movie in movies:
                        print(f"{idx}:\t{movie[0]}: {movie[1]}")
                        idx+=1

                else:
                    print(f"No se ha encontrado ninguna pelicula.")

            except (TypeError, ValueError) as e:
                print(f"[ERROR] No se ha podido buscar el ranking de mejores peliculas. \n{e}\n")

        case 7:
            # Salir
            print("Cerrando programa...")
            break