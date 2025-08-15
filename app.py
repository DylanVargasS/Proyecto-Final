#Emily Murillo y Dylan Vargas

from flask import Flask, render_template, request, redirect, url_for
from tmdb_client import TMDB_API_Client
from config import TMDB_API_KEY, TMDB_IMAGE_BASE_URL

app = Flask(__name__)

tmdb_client = TMDB_API_Client(api_key=TMDB_API_KEY)

@app.route('/')
def index():
    """
    Ruta de la página de inicio.
    Muestra películas populares y permite buscar y filtrar por género.
    """
    try:
        
        all_genres = tmdb_client.get_genres()
        genres_list = sorted(all_genres.items(), key=lambda item: item[1]) 
        
        genre_filter_id = request.args.get('genre', type=int)

        popular_movies = tmdb_client.get_popular_movies()

        
        if genre_filter_id:
            filtered_movies = []
            for movie in popular_movies:
                
                if genre_filter_id in movie.genre_ids:
                    filtered_movies.append(movie)
            popular_movies = filtered_movies

        return render_template(
            'index.html',
            movies=popular_movies,
            image_base_url=TMDB_IMAGE_BASE_URL,
            all_genres=genres_list,
            selected_genre_id=genre_filter_id
        )
    except Exception as e:
        
        return render_template('error.html', message=f"No se pudieron cargar las películas populares: {e}")

@app.route('/search')
def search_results():
    """
    Ruta para la página de resultados de búsqueda.
    Muestra películas que coinciden con el término de búsqueda.
    """
    query = request.args.get('query', '').strip()
    if not query:
        return redirect(url_for('index')) 

    try:
        search_results = tmdb_client.search_movies(query)
        return render_template(
            'search_results.html',
            query=query,
            movies=search_results,
            image_base_url=TMDB_IMAGE_BASE_URL
        )
    except Exception as e:
        return render_template('error.html', message=f"Error al buscar películas: {e}")

@app.route('/movie/<int:movie_id>')
def movie_details(movie_id):
    """
    Ruta para la página de detalles de una película específica.
    Muestra información detallada de la película.
    """
    try:
        movie = tmdb_client.get_movie_details(movie_id)
        if not movie:
            return render_template('error.html', message="Película no encontrada.", status_code=404)

        
        all_genres_map = tmdb_client.get_genres()
        movie_genres_names = movie.get_genres_names(all_genres_map)

        return render_template(
            'movie_details.html',
            movie=movie,
            image_base_url=TMDB_IMAGE_BASE_URL,
            movie_genres_names=movie_genres_names
        )
    except Exception as e:
        return render_template('error.html', message=f"Error al obtener detalles de la película: {e}")


@app.errorhandler(404)
def page_not_found(e):
    return render_template('error.html', message="Página no encontrada.", status_code=404), 404

@app.errorhandler(500)
def internal_server_error(e):
    return render_template('error.html', message="Error interno del servidor.", status_code=500), 500

if __name__ == '__main__':
    
    app.run(debug=True)
