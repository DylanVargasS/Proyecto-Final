class Movie:
    """
    Representa los datos de una película o serie de TV obtenidos de la API de TMDB.
    """
    def __init__(self, json_data):
        """
        Constructor de la clase Movie.
        Mapea los datos JSON de TMDB a los atributos del objeto Movie.

        Args:
            json_data (dict): Un diccionario JSON que contiene los datos de la película/serie
                              tal como los devuelve la API de TMDB.
        """
        self.id = json_data.get('id')
        self.title = json_data.get('title') or json_data.get('name') 
        self.release_date = json_data.get('release_date') or json_data.get('first_air_date') 
        self.overview = json_data.get('overview') 
        self.poster_path = json_data.get('poster_path') 
        self.vote_average = json_data.get('vote_average') 
        self.genre_ids = json_data.get('genre_ids', []) 
        self.genres = json_data.get('genres', []) 
        self.cast = json_data.get('credits', {}).get('cast', []) 

    def get_full_poster_url(self, base_url):
        """
        Construye la URL completa del póster de la película/serie.

        Args:
            base_url (str): La URL base para las imágenes de TMDB (ej. 'https://image.tmdb.org/t/p/w500').

        Returns:
            str: La URL completa del póster, o una URL de imagen de marcador de posición si no hay póster.
        """
        if self.poster_path:
            return f"{base_url}{self.poster_path}"
        
        return "https://placehold.co/500x750/cccccc/333333?text=No+Poster"

    def get_release_year(self):
        """
        Extrae solo el año de la fecha de lanzamiento.

        Returns:
            str: El año de lanzamiento (ej. '2023'), o una cadena vacía si no hay fecha.
        """
        if self.release_date and len(self.release_date) >= 4:
            return self.release_date[:4]
        return ""

    def get_genres_names(self, all_genres):
        """
        Mapea los IDs de los géneros a sus nombres correspondientes.

        Args:
            all_genres (dict): Un diccionario donde las claves son los IDs de género y los valores son los nombres.

        Returns:
            list: Una lista de nombres de géneros.
        """
        if self.genres: 
            return [genre['name'] for genre in self.genres]
        
        
        return [all_genres.get(genre_id, 'Desconocido') for genre_id in self.genre_ids]

