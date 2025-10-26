# 🚀 Railway Deployment Guide

This document provides step-by-step instructions for deploying the De Tafels app to Railway via GitHub.

## Prerequisites

- GitHub account
- Railway account (free tier available)
- Git installed on your machine

## Files Added for Deployment

The following files have been created/updated for Railway deployment:

- `Procfile` - Tells Railway how to run the app
- `requirements.txt` - Updated with gunicorn
- `runtime.txt` - Specifies Python version
- `app.py` - Updated to use environment variables for secret key

## Deployment Steps

### 1. Initialize Git Repository (if not already done)

```bash
cd /Users/maartenaelvoet/Documents/GitHub/_tools/detafels
git init
```

### 2. Create .gitignore (already exists)

The `.gitignore` file already excludes:
- `__pycache__/` 
- `venv/`
- `.env` 
- IDE files
- OS files

### 3. Add and Commit Files

```bash
git add .
git commit -m "Prepare for Railway deployment"
```

### 4. Create GitHub Repository

1. Go to [GitHub](https://github.com) and create a new repository
2. Don't initialize with README (you already have one)
3. Copy the repository URL (e.g., `https://github.com/yourname/detafels.git`)

### 5. Push to GitHub

```bash
git branch -M main
git remote add origin https://github.com/yourname/detafels.git
git push -u origin main
```

Replace `https://github.com/yourname/detafels.git` with your actual repository URL.

### 6. Deploy on Railway

1. Go to [railway.app](https://railway.app)
2. Sign up/log in with your GitHub account
3. Click **New Project**
4. Select **Deploy from GitHub**
5. Authorize Railway to access your GitHub account (if needed)
6. Select your `detafels` repository
7. Railway will automatically:
   - Detect it's a Python app
   - Install dependencies from `requirements.txt`
   - Run the app using the `Procfile`
   - Generate a public URL

### 7. Add Security Environment Variables

**Required for production security:**

1. In your Railway project, go to **Settings** → **Variables**
2. Add the following variables:

   **SECRET_KEY** (Required):
   - **Name**: `SECRET_KEY`
   - **Value**: Generate with `python -c "import secrets; print(secrets.token_hex(32))"`
   - Click **Add**

   **FLASK_ENV** (Required for production):
   - **Name**: `FLASK_ENV`
   - **Value**: `production`
   - Click **Add**

**Security Notes:**
- `SECRET_KEY` is used to encrypt session data - never commit this to your code
- `FLASK_ENV=production` disables debug mode and enables HTTPS enforcement
- These settings enable secure cookies, HTTPS-only connections, and CSRF protection

### 8. Access Your Deployed App

Railway will provide you with a public URL like:
```
https://your-app-name.up.railway.app
```

## Updating Your App

To deploy updates:

```bash
git add .
git commit -m "Your update message"
git push
```

Railway will automatically detect changes and redeploy.

## Troubleshooting

### Build Fails

- Check Railway logs for errors
- Ensure all dependencies are in `requirements.txt`
- Verify `Procfile` syntax is correct

### App Doesn't Load

- Check that the Flask app is named `app` (which it is)
- Verify `Procfile` uses correct module name
- Check Railway deployment logs

### Session Issues

- Make sure `SECRET_KEY` environment variable is set in Railway
- Check that cookies are enabled in your browser

## Local Testing with Gunicorn

Test production locally before deploying:

```bash
# Install gunicorn
pip install gunicorn

# Run with gunicorn
gunicorn app:app
```

Visit http://localhost:8000 to test.

## Files Overview

- `app.py` - Main Flask application
- `Procfile` - Railway deployment config (`web: gunicorn app:app`)
- `requirements.txt` - Python dependencies (Flask, gunicorn, security packages)
- `runtime.txt` - Python version specification
- `.gitignore` - Excludes venv, cache files, etc.

## Security Features Implemented

This application includes production-ready security features:

### Core Security
- ✅ **Debug mode disabled** in production (via `FLASK_ENV=production`)
- ✅ **Secure SECRET_KEY** stored in environment variables
- ✅ **HTTPS enforcement** via Flask-Talisman
- ✅ **Secure cookies** (HTTPOnly, Secure, SameSite)

### Attack Protection
- ✅ **XSS Protection** via Content Security Policy (CSP)
- ✅ **CSRF Protection** via Flask-SeaSurf
- ✅ **SQL Injection protection** (N/A - no database, but ORM pattern ready)
- ✅ **Strict Transport Security** (HSTS) headers

### Dependencies
- `Flask==3.0.3` - Latest stable Flask
- `gunicorn==22.0.0` - Production WSGI server
- `flask-talisman==1.1.0` - Security headers and HTTPS
- `flask-seasurf==1.1.1` - CSRF protection

### Testing Security Locally

To test with production-like security settings:
```bash
export FLASK_ENV=production
export SECRET_KEY=$(python -c "import secrets; print(secrets.token_hex(32))")
gunicorn app:app
```

## Next Steps

After deployment:

1. Test all features on the live URL
2. Share the URL with users
3. Monitor usage in Railway dashboard
4. Set up custom domain (Railway Pro) if needed
5. Consider running `pip-audit` regularly to check for vulnerabilities

---

**Happy Deploying! 🎉**

