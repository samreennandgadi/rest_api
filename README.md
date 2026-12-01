REST API FROM SCRATCH

Project: User Management API Framework: Python + FastAPI Purpose: Learn
what an API is and understand GET, POST, PUT, DELETE, HTTP status codes,
Swagger documentation, and basic API testing.

1. WHAT YOU WILL BUILD

A small User Management REST API.

It will let a client: - Create a user (POST) - Get all users (GET) - Get
one user by ID (GET) - Update a user (PUT) - Delete a user (DELETE)

This first learning version stores users in Python memory. It does NOT
use a database. This keeps the focus on HTTP and REST concepts. Data
disappears when you stop/restart the server. A later project can replace
this store with PostgreSQL or Supabase.

2. WHAT IS AN API?

API means Application Programming Interface.

An API is a defined way for two software applications to communicate.

Example: - A mobile app asks the backend for user information. - The
backend receives the request. - It processes the request. - It sends a
response, usually JSON.

The client does not directly access the backend’s internal Python
variables. It communicates through defined URLs called endpoints.

A REST API commonly uses: - HTTP methods to describe the action - URLs
to identify resources - JSON to send and receive data - HTTP status
codes to describe the result

In this project, “users” are the resource.

3. HTTP METHODS

GET: Read information. It should not create, update, or delete data.
Example: GET /users/1

POST: Create a new resource. Example: POST /users

PUT: Replace/update an existing resource using the supplied
representation. Example: PUT /users/1

DELETE: Delete a resource. Example: DELETE /users/1

4. HTTP STATUS CODES

200 OK: The request succeeded. Used here for successful GET and PUT.

201 Created: A new user was successfully created.

204 No Content: The deletion succeeded. The response intentionally has
no body.

404 Not Found: The requested user ID does not exist.

422 Unprocessable Entity: FastAPI/Pydantic rejected invalid request
data, such as a missing field or an email value that is not a valid
email address.

5. REQUIREMENTS

Install: - Python 3.10 or later (Python 3.11 or 3.12 is a good choice) -
VS Code (optional but recommended) - Terminal - Internet access for
installing packages

6. CREATE THE PROJECT

On macOS, open Terminal and run:

    mkdir rest-api-from-scratch
    cd rest-api-from-scratch

Create a virtual environment:

    python3 -m venv venv

Activate it:

    source venv/bin/activate

Your terminal should now show (venv).

Upgrade pip:

    python -m pip install --upgrade pip

Install the required packages:

    pip install fastapi "uvicorn[standard]" "pydantic[email]"

Save the dependencies:

    pip freeze > requirements.txt

7. CREATE THE FILES

Create this structure:

    rest-api-from-scratch/
        main.py
        requirements.txt
        README.txt

If using VS Code, from the project folder run:

    code .

Create a file named main.py. Copy the complete code from section 8 of
the accompanying project guide into main.py.

IMPORTANT: The file must be named main.py, and the FastAPI variable in
the code must be named app. Therefore the run command is:

    uvicorn main:app --reload

The format is: uvicorn MODULE_NAME:FASTAPI_VARIABLE –reload

Do not use “uvicorn apidemo:supabaseapi” unless you really have a file
named apidemo.py containing a FastAPI variable named supabaseapi.

8. RUN THE APPLICATION

Make sure the terminal is in the folder containing main.py and that the
virtual environment is activated.

Run:

    uvicorn main:app --reload

Expected message includes:

    Uvicorn running on http://127.0.0.1:8000

Keep this terminal open while testing. To stop the server, press CTRL+C.

If you get “Could not import module main”: - Run pwd and ls -la. -
Confirm main.py is in the current folder. - Confirm the virtual
environment is activated. - Confirm the code contains app = FastAPI(). -
Check the full error traceback; it may identify a missing package or a
Python syntax error.

9. OPEN SWAGGER DOCUMENTATION

Open this address in your browser:

    http://127.0.0.1:8000/docs

FastAPI creates interactive Swagger/OpenAPI documentation automatically.
Expand an endpoint, click “Try it out”, enter any required values, and
click “Execute”.

Alternative documentation:

    http://127.0.0.1:8000/redoc

10. TEST THE ENDPOINTS

A. CREATE USER - POST /users

In Swagger, open POST /users, click Try it out, and use:

    {
      "name": "Sam",
      "email": "sam@example.com"
    }

Click Execute.

Expected: - Status: 201 Created - Response includes an id, name, and
email.

B. GET ALL USERS - GET /users

Execute GET /users.

Expected: - Status: 200 OK - A JSON list of users.

C. GET ONE USER - GET /users/1

Use the ID returned by the create operation. Do not assume it will
always be 1 if you have already created users.

Expected: - Status: 200 OK - One user’s JSON details.

D. UPDATE USER - PUT /users/1

Use an existing ID and send the complete replacement representation:

    {
      "name": "Sam N",
      "email": "sam.n@example.com"
    }

Expected: - Status: 200 OK - Updated user details.

PUT means send the complete set of fields required by this API. If you
want to change only one field, a PATCH endpoint is commonly used; this
starter project focuses on PUT as required by the assignment.

E. DELETE USER - DELETE /users/1

Use an existing ID.

Expected: - Status: 204 No Content - No response body. This is normal
for a 204 response.

Then try GET /users/1 again.

Expected: - Status: 404 Not Found

11. TEST VALIDATION

Try POST /users with:

    {
      "name": "Sam",
      "email": "not-an-email"
    }

Expected: - Status: 422 Unprocessable Entity - FastAPI returns
validation details.

Try a request with the name missing. It should also return 422.

12. TEST WITH CURL (OPTIONAL)

Create a user:

    curl -X POST http://127.0.0.1:8000/users \
      -H "Content-Type: application/json" \
      -d '{"name":"Sam","email":"sam@example.com"}'

Get all users:

    curl http://127.0.0.1:8000/users

Get user ID 1:

    curl http://127.0.0.1:8000/users/1

Update user ID 1:

    curl -X PUT http://127.0.0.1:8000/users/1 \
      -H "Content-Type: application/json" \
      -d '{"name":"Sam Updated","email":"updated@example.com"}'

Delete user ID 1:

    curl -i -X DELETE http://127.0.0.1:8000/users/1

The -i option displays the HTTP status line and headers.

13. HOW A REQUEST WORKS

Example: POST /users

1.  The client sends an HTTP POST request to /users.

2.  The request body contains JSON.

3.  FastAPI receives the request.

4.  Pydantic validates name and email.

5.  The endpoint creates a user and assigns an ID.

6.  The API returns JSON and status 201 Created.

7.  Swagger displays the response.

8.  IMPORTANT CONCEPTS

    Endpoint: A URL and HTTP method combination that performs an API
    operation.

Resource: The thing the API manages. Here, the resource is a user.

Request: Information sent by the client to the server.

Request body: Data sent with a request, usually JSON for POST and PUT.

Response: Information returned by the server.

JSON: A common text format for structured data.

Path parameter: A value inside the URL, such as the {user_id} in
/users/{user_id}.

Status code: A numeric result that tells the client whether the request
succeeded or why it failed.

Swagger/OpenAPI: A machine-readable API description and an interactive
documentation UI.

15. COMMON ERRORS

Error: Could not import module “main” Fix: Ensure main.py exists in the
current directory. Run uvicorn main:app from that directory.

Error: Attribute “app” not found Fix: Ensure main.py contains app =
FastAPI(), or change the command to use the actual variable name.

Error: No module named fastapi Fix: Activate venv and run pip install
fastapi “uvicorn[standard]” “pydantic[email]”.

Error: Address already in use Fix: Stop the other server with CTRL+C, or
use another port: uvicorn main:app –reload –port 8001

Error: 404 Not Found Fix: Check the URL, endpoint path, and user ID.

Error: 422 Unprocessable Entity Fix: Check the JSON body, required
fields, and email format.

16. GITHUB DELIVERABLE

Create a GitHub repository named:

    rest-api-from-scratch

Before uploading, ensure venv is not committed. Add a .gitignore file
containing:

    venv/
    __pycache__/
    .DS_Store
    .env

Then run:

    git init
    git add main.py requirements.txt README.txt .gitignore
    git commit -m "Build beginner REST API with FastAPI"
    git branch -M main
    git remote add origin YOUR_GITHUB_REPOSITORY_URL
    git push -u origin main

Replace YOUR_GITHUB_REPOSITORY_URL with the URL of your own repository.

17. ASSIGNMENT CHECKLIST

[ ] Explain what an API is. [ ] Explain GET, POST, PUT, and DELETE. [ ]
Create a FastAPI application. [ ] Create a user with POST. [ ] Retrieve
users with GET. [ ] Update a user with PUT. [ ] Delete a user with
DELETE. [ ] Demonstrate status codes 200, 201, 204, 404, and 422. [ ]
Open and demonstrate Swagger documentation. [ ] Test all endpoints. [ ]
Upload the code and README to GitHub.

18. LIMITATIONS AND NEXT STEPS

This is a teaching project with in-memory storage. It is not suitable
for real production data because: - All data is lost when the server
restarts. - It has no database persistence. - It has no authentication
or authorization. - It has no rate limiting or production monitoring.

Next improvements: 1. Store users in PostgreSQL or Supabase. 2. Add
SQLAlchemy or another database layer. 3. Add authentication and
authorization. 4. Add automated tests using pytest and FastAPI
TestClient. 5. Add logging, configuration management, and deployment.

END OF README