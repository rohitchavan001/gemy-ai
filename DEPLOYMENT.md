# 🚀 Deploy Gemy to Cloud (Free)

Your app will be accessible 24/7 from any device, even when your laptop is off!

---

## Option 1: Render (Recommended) ⭐

**Free Tier**: 750 hours/month, sleeps after 15 min inactivity

### Steps:
1. Go to [render.com](https://render.com)
2. Sign up with GitHub
3. Click "New +" → "Web Service"
4. Connect your GitHub repo (or upload files)
5. Settings:
   - **Name**: gemy-ai-assistant
   - **Build Command**: `pip install -r requirements-web.txt`
   - **Start Command**: `gunicorn web_app:app`
   - **Environment Variables**:
     - `GROQ_API_KEY` = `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`
6. Click "Create Web Service"
7. Wait 5-10 minutes
8. Your URL: `https://gemy-ai-assistant.onrender.com`

**Note**: Free tier sleeps after 15 min. First request takes 30-60 seconds to wake up.

---

## Option 2: Railway

**Free Tier**: $5 credit/month (enough for small usage)

### Steps:
1. Go to [railway.app](https://railway.app)
2. Sign up with GitHub
3. Click "New Project" → "Deploy from GitHub repo"
4. Select your repo
5. Add environment variable:
   - `GROQ_API_KEY` = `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`
6. Railway auto-detects settings from `railway.json`
7. Your URL: `https://your-app.up.railway.app`

---

## Option 3: Fly.io

**Free Tier**: 3 small VMs

### Steps:
1. Install flyctl: [fly.io/docs/hands-on/install-flyctl](https://fly.io/docs/hands-on/install-flyctl/)
2. Run in terminal:
```bash
fly auth signup
fly launch
fly secrets set GROQ_API_KEY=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
fly deploy
```
3. Your URL: `https://your-app.fly.dev`

---

## Option 4: PythonAnywhere

**Free Tier**: 1 web app, limited CPU

### Steps:
1. Go to [pythonanywhere.com](https://www.pythonanywhere.com)
2. Sign up for free account
3. Upload your files
4. Create new web app (Flask)
5. Set WSGI file to point to `web_app.py`
6. Add environment variable in web tab
7. Your URL: `https://yourusername.pythonanywhere.com`

---

## Quick Deploy with Render (No GitHub)

If you don't have GitHub:

1. Create account on [render.com](https://render.com)
2. Click "New +" → "Web Service"
3. Choose "Public Git repository"
4. Or use "Deploy from Docker" and upload files manually
5. Follow settings above

---

## What Works When Deployed:

✅ Chat with AI (Groq API)
✅ Calculator (math calculations)
✅ Weather, search, Wikipedia
✅ Notes, clipboard
✅ Timers, reminders
✅ Access from any device
✅ Works 24/7

❌ System info (battery, CPU) - no physical hardware
❌ Opening apps - no desktop environment
❌ Screenshots - no screen to capture

---

## Testing Locally First:

Before deploying, test locally:
```bash
.\run_web.bat
```

Then open: `http://localhost:5000`

---

## Cost Comparison:

| Platform | Free Tier | Best For |
|----------|-----------|----------|
| **Render** | 750 hrs/mo | Demos, personal use |
| **Railway** | $5 credit/mo | Active development |
| **Fly.io** | 3 VMs | Always-on apps |
| **PythonAnywhere** | 1 app | Simple hosting |

---

## Recommended: Render

- Easiest setup
- No credit card required
- Good free tier
- Auto-deploys from GitHub
- Perfect for demos/presentations

**Your app will be live at**: `https://gemy-ai-assistant.onrender.com`

---

## Need Help?

1. Test locally first: `.\run_web.bat`
2. Check logs on hosting platform
3. Verify API key is set correctly
4. Make sure `requirements-web.txt` is used (not `requirements.txt`)

---

## Files Created for Deployment:

- `render.yaml` - Render configuration
- `railway.json` - Railway configuration  
- `Procfile` - General deployment config
- `requirements-web.txt` - Web-only dependencies
- `web_app.py` - Flask web server

**Ready to deploy!** 🚀
