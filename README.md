# URL Endpoint and Parameter Counter

A small FastAPI service, packaged in Docker, that receives URLs, splits each one into an endpoint (the path) and its query parameters, and keeps a running count of how many times each endpoint and each parameter name has been seen.

## Requirements

- Docker

## Run

From the project folder:

```
docker build -t openapi-app .
docker run -p 8000:80 openapi-app
```

The app is then available at `http://localhost:8000`. The interactive API documentation (Swagger UI, generated from the OpenAPI spec) is at `http://localhost:8000/docs`, and the raw OpenAPI spec is at `http://localhost:8000/openapi.json`.

To run without Docker (Python 3.12 or newer):

```
pip install -r requirements.txt
fastapi dev main.py
```

## Endpoints

### POST /urls

Receives a JSON list of URLs, updates the counts, and returns the current totals. A list may contain a single URL, so URLs can be sent one at a time or in batches.

Request body:

```json
[
  "http://example.com/items/5?a=1&a=2",
  "http://example.com/items/5?b=3",
  "http://example.com/users?name=dan&sort=asc",
  "http://example.com/users?name=eve",
  "http://example.com/health"
]
```

Response (after the request above, starting from empty counts):

```json
{
  "endpoints": {
    "/items/5": 2,
    "/users": 2,
    "/health": 1
  },
  "parameters": {
    "a": 2,
    "b": 1,
    "name": 2,
    "sort": 1
  }
}
```

### GET /urls

Returns the current counts in the same format as the POST response, without changing anything.

### DELETE /urls

Clears all counts.

## Assumptions and behavior

- Endpoints are identified by their path only. The host is ignored, so `http://a.com/users` and `http://b.com/users` count as the same endpoint.
- An empty path is treated as `/`, so `http://example.com` and `http://example.com/` count together.
- Path values are not normalized: `/items/5` and `/items/6` are different endpoints.
- Every appearance of a parameter is counted. A parameter that appears twice in one URL (`?a=1&a=2`) adds 2 to its count.
- Parameters with empty values (`?q=`) are counted.
- Parameter names are case-sensitive (`a` and `A` are different parameters).
- URLs without a scheme or a host (for example `not a url` or `example.com/users`) are skipped.
- Counts are kept in memory in a single process. They are reset when the app restarts, and are not shared between several processes or containers.
