# app.py
from flask import Flask, render_template, request, redirect, url_for
from db_manager import init_db, add_drug, get_all_drugs
from models import Drug

# Create the Flask application instance
app = Flask(__name__)

# Initialize the database when the application starts
# (This is safe to call multiple times with 'CREATE TABLE IF NOT EXISTS')
init_db()

# Route for the main page - displays all drugs
@app.route('/')
def index():
    drugs = get_all_drugs()
    # Render an HTML template called 'index.html' and pass the drugs data to it
    # Pass search_query as empty string if not searching
    return render_template('index.html', drugs=drugs, search_query='')

# Route for adding a new drug - handles both showing the form and processing the submission
@app.route('/add', methods=['GET', 'POST'])
def add_drug_route():
    if request.method == 'POST':
        # Get data from the form submitted via POST
        name = request.form['name']
        price_str = request.form['price']

        try:
            price = float(price_str)
            if price < 0:
                raise ValueError("Price must be non-negative.")
        except ValueError:
            # You might want to show an error message here
            return "Invalid price entered.", 400

        # Create a Drug object and add it to the database
        new_drug = Drug(name=name, price=price) # date_added handled by model
        add_drug(new_drug)

        # Redirect back to the main page after successful addition
        return redirect(url_for('index'))

    # If it's a GET request, just show the add form
    # Render an HTML template called 'add.html'
    return render_template('add.html')

# Route for searching drugs
@app.route('/search')
def search():
    query = request.args.get('q', '') # Get the search term from the URL parameters

    if not query:
        # If no query is provided, redirect to the main page
        return redirect(url_for('index'))

    # Fetch all drugs and filter them based on the query (case-insensitive)
    all_drugs = get_all_drugs()
    results = [d for d in all_drugs if query.lower() in d['name'].lower()]

    # Render the index.html template, but pass the filtered results instead of all drugs
    # Pass the search query so the template knows to show a "results for..." message
    return render_template('index.html', drugs=results, search_query=query)


if __name__ == '__main__':
    # Run the Flask development server
    # debug=True helps with development by reloading the server on code changes
    app.run(debug=True)