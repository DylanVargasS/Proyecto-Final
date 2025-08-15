import requests
from config import TMDB_API_KEY, TMDB_IMAGE_BASE_URL
from models import Movie

class TMDB_API_Client:
    """
    Encapsula toda la lógica para interactuar con la API de TheMovieDB (TMDB).
    Utiliza la clave de API v3.
    """
    def __init__(self, api_key=TMDB_API_KEY, base_url="https://api.themoviedb.org/3/"):
        """
        Inicializa el cliente de la API de TMDB.

        Args:
            api_key (str): Tu clave de API de TMDB (v3).
            base_url (str): La URL base para las solicitudes a la API de TMDB.
        """
        self.api_key = api_key
        self.base_url = base_url
        self._genres_cache = {} 
    def _make_request(self, endpoint, params=None):
        """
        Realiza una solicitud GET genérica a la API de TMDB.

        Args:
            endpoint (str): El endpoint específico de la API (ej. "movie/popular").
            params (dict, optional): Parámetros de consulta adicionales. Por defecto es None.

        Returns:
            dict or None: El diccionario JSON de la respuesta, o None si hay un error.
        """
        url = f"{self.base_url}{endpoint}"
        
        
        if params is None:
            params = {}
        
        params['api_key'] = self.api_key
        
        try:
            response = requests.get(url, params=params)
            response.raise_for_status() 
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error al conectar con la API de TMDB: {e}")
            return None

    def get_popular_movies(self, page=1):
        """
        Obtiene una lista de películas populares.

        Args:
            page (int): El número de página de resultados a obtener. Por defecto es 1.

        Returns:
            list: Una lista de objetos Movie, o una lista vacía si hay un error.
        """
        data = self._make_request("movie/popular", params={'page': page})
        if data and 'results' in data:
            return [Movie(item) for item in data['results']]
        return []

    def search_movies(self, query, page=1):
        """
        Busca películas por un término de búsqueda.

        Args:
            query (str): El término de búsqueda.
            page (int): El número de página de resultados a obtener. Por defecto es 1.

        Returns:
            list: Una lista de objetos Movie que coinciden con la búsqueda, o una lista vacía.
        """
        if not query:
            return []
        data = self._make_request("search/movie", params={'query': query, 'page': page})
        if data and 'results' in data:
            return [Movie(item) for item in data['results']]
        return []

    def get_movie_details(self, movie_id):
        """
        Obtiene información detallada de una película específica.
        Incluye créditos para obtener el elenco.

        Args:
            movie_id (int): El ID de la película.

        Returns:
            Movie or None: Un objeto Movie con detalles completos, o None si no se encuentra.
        """
        
        data = self._make_request(f"movie/{movie_id}", params={'append_to_response': 'credits'})
        if data:
            return Movie(data)
        return None

    def get_genres(self):
        """
        Obtiene la lista de todos los géneros disponibles en TMDB y los almacena en caché.

        Returns:
            dict: Un diccionario donde las claves son los IDs de género y los valores son los nombres.
                  Ejemplo: {28: 'Action', 12: 'Adventure', ...}
        """
        if not self._genres_cache:
            data = self._make_request("genre/movie/list")
            if data and 'genres' in data:
                self._genres_cache = {genre['id']: genre['name'] for genre in data['genres']}
        return self._genres_cache

    
    def get_popular_tv_shows(self, page=1):
        """
        Obtiene una lista de series de TV populares.
        """
        data = self._make_request("tv/popular", params={'page': page})
        if data and 'results' in data:
            return [Movie(item) for item in data['results']]
        return []

    def search_tv_shows(self, query, page=1):
        """
        Busca series de TV por un término de búsqueda.
        """
        if not query:
            return []
        data = self._make_request("search/tv", params={'query': query, 'page': page})
        if data and 'results' in data:
            return [Movie(item) for item in data['results']]
        return []

    def get_tv_show_details(self, tv_id):
        """
        Obtiene información detallada de una serie de TV específica.
        """
        data = self._make_request(f"tv/{tv_id}", params={'append_to_response': 'credits'})
        if data:
            return Movie(data)
        return None
