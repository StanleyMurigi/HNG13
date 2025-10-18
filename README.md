```markdown


```bash
git clone <your-repo-url>
cd backend-wizards-profile
```


2. Create and activate a virtual environment:


```bash
python3 -m venv env
source env/bin/activate # macOS / Linux
env\Scripts\activate # Windows (PowerShell/cmd)
```


3. Install dependencies:


```bash
pip install -r requirements.txt
```


4. Copy `.env.example` to `.env` and fill in your details:


```bash
cp .env.example .env
# Edit .env with your email, name, and stack
```


5. Run the server:


```bash
python app.py
```


6. Test the endpoint:


```bash
curl http://127.0.0.1:5000/me
```


You should receive a JSON response like:


```json
{
"status": "success",
"user": {"email": "you@example.com", "name": "Your Full Name", "stack": "Python/Flask"},
"timestamp": "2025-10-18T12:34:56.789Z",
"fact": "A random cat fact"
}
```


## Notes & best practices


- The app uses a 3s timeout by default for the Cat Facts API. Adjust with `CATFACT_TIMEOUT`.
- Avoid using `debug=True` in production.
- For deployment, consider using a production WSGI server (e.g., Gunicorn) and add rate-limiting if public.


## Deployment suggestions


- **Railway**, **Heroku**, **AWS Elastic Beanstalk**, or a small VPS are acceptable for cohort guidelines (Vercel is forbidden).
- Set environment variables on the host/service (do not commit `.env` to git).


## Checklist for submission


- Ensure `/me` returns the exact JSON structure every request.
- Verify `Content-Type: application/json` header is present.
- Verify timestamp is current UTC ISO 8601 and updates per request.
- Verify `fact` changes between requests (or at least is fetched every request).


---
