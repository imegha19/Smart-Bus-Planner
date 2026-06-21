# Smart Bus Planner

Smart Bus Planner is a Flask-based web application that helps users find available bus routes between locations and recommends the best option based on departure time.

## Features

### User Features

* Search buses by source and destination
* View multiple matching buses
* Smart bus recommendation
* Beautiful route results page
* No-route-found handling

### Admin Features

* Add new bus routes
* View all available routes
* Delete routes
* Manage routes through an admin dashboard

## Tech Stack

* Python
* Flask
* SQLite
* HTML
* CSS
* Jinja2 Templates

## Project Structure

smartbusplanner/

* app.py
* database/

  * bus.db
  * create_db.py
  * view_buses.py
* templates/

  * index.html
  * search.html
  * result.html
  * no_route.html
  * admin.html
* static/

  * images/

    * bus-bg.jpg

## How to Run

1. Install Flask

```bash
pip install flask
```

2. Run the application

```bash
python app.py
```

3. Open in browser

```text
http://127.0.0.1:5000
```

## Future Improvements

* Route suggestions with transfers
* Live route updates
* Route editing functionality
* User authentication
* Bus tracking integration

## Author

Megha Sharma
B.Tech CSE (Data Science)
