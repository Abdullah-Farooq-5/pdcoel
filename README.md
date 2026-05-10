# Apache Solr Student Search Portal
A web-based search interface built with Apache Solr and Flask.

## Features
- Full-text search
- Autocomplete suggestions
- Faceted navigation
- Sorting and filtering
- Pagination

## Setup
1. Start Solr: `bin/solr start -e cloud`
2. Index data: `bin/solr post -c students students.csv`
3. Run Flask: `python3 app.py`
4. Open: http://localhost:5000
