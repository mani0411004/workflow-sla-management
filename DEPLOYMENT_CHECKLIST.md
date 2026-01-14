# ✅ Deployment Checklist

## Pre-Deployment (Local)

### Files Ready
- [ ] `requirements.txt` exists
- [ ] `Procfile` exists  
- [ ] `.gitignore` exists
- [ ] `app.py` updated (production config)

### Testing
- [ ] App runs locally: `python app.py`
- [ ] App works with gunicorn: `gunicorn app:app`
- [ ] Can create a request
- [ ] Can update status
- [ ] No errors in console

### Git Setup
- [ ] `git init` (if needed)
- [ ] `git add .`
- [ ] `git commit -m "Add deployment configuration"`

## GitHub

### Repository
- [ ] GitHub account created
- [ ] New repository created
- [ ] Repository is PUBLIC (easier access)

### Push Code
- [ ] `git remote add origin https://github.com/YOUR_USERNAME/REPO.git`
- [ ] `git branch -M main`
- [ ] `git push -u origin main`
- [ ] Code appears on GitHub

## Render Setup

### Account & Service
- [ ] Render.com account created
- [ ] Email verified
- [ ] GitHub account authorized to Render
- [ ] New Web Service created
- [ ] Repository selected

### Configuration
- [ ] Name: `workflow-sla-system`
- [ ] Region: Selected (e.g., Ohio)
- [ ] Branch: `main`
- [ ] Build Command: `pip install -r requirements.txt`
- [ ] Start Command: `gunicorn app:app`

### Environment Variables
- [ ] FLASK_ENV = `production`
- [ ] SECRET_KEY = `[random_hex_key]`
  - Generate with: `python -c "import secrets; print(secrets.token_hex(32))"`

### Deploy
- [ ] Click "Create Web Service"
- [ ] Wait for build (2-3 minutes)
- [ ] Status shows "Live" (green)
- [ ] Logs show "Listening on..."

## Post-Deployment Testing

### URL Access
- [ ] Render provides public URL
- [ ] URL is https:// (secure)
- [ ] URL loads without 502 error
- [ ] Website appears correctly

### Functionality
- [ ] Dashboard shows (KPIs visible)
- [ ] "New Request" button works
- [ ] Can create a request
  - Title: "Test Request"
  - Priority: High
  - Description: "Testing deployment"
- [ ] Request appears on dashboard
- [ ] "Manage" button works
- [ ] Can update status
  - Open → In Progress
- [ ] Audit trail updates
- [ ] Try invalid transition (Closed → Open) → Error shown

### Performance
- [ ] Page loads quickly
- [ ] No console errors (check browser DevTools)
- [ ] Styling looks correct
- [ ] All features responsive

## Final Verification

- [ ] Share URL with someone
- [ ] They can view the app
- [ ] No database errors
- [ ] No Python errors
- [ ] Ready to demo in interview

## Documentation

- [ ] Read DEPLOYMENT_GUIDE.md (full instructions)
- [ ] Read PRODUCTION_NOTES.md (architecture)
- [ ] Review DEPLOYMENT_QUICK_CARD.txt (quick ref)
- [ ] Memorize interview talking points

## Interview Ready

- [ ] Can explain deployment
- [ ] Can explain Gunicorn vs Flask
- [ ] Understand requirements.txt
- [ ] Know what Procfile does
- [ ] Familiar with environment variables
- [ ] Ready for "tell me how you deployed this" question
- [ ] Live URL ready to share
- [ ] Can demo features live

---

## Troubleshooting Checklist

If deployment fails:

### Build Fails
- [ ] Check requirements.txt syntax (no extra spaces)
- [ ] Verify all packages exist on PyPI
- [ ] Check Render logs for specific error

### App Won't Start  
- [ ] Verify Procfile format: `web: gunicorn app:app`
- [ ] Check that `app.py` has Flask app object named `app`
- [ ] Test gunicorn locally: `gunicorn app:app`

### 502 Bad Gateway
- [ ] Check Render logs for error message
- [ ] Verify environment variables are set
- [ ] Check that SECRET_KEY is provided
- [ ] Try manual restart from Render dashboard

### Database Missing
- [ ] This is normal! SQLite data resets on Render
- [ ] Fresh database is fine for demo
- [ ] Can recreate test data manually

### Import Errors
- [ ] Verify all imports are in requirements.txt
- [ ] Check Python package names match imports
- [ ] Example: `pip install Flask` → `import flask`

---

## Success Criteria

✅ You've succeeded when:

1. Render shows "Live" status (green)
2. Public URL is accessible
3. App loads without 502 error
4. Can create and manage requests
5. Audit trail works
6. No error messages
7. Friends can access via URL
8. Can explain deployment in interview
9. Live demo is ready
10. You understand each deployment file

---

## Timeline

- [x] Setup deployment files: 15 min
- [ ] Git setup: 5 min
- [ ] GitHub push: 2 min
- [ ] Render account: 3 min
- [ ] Render configuration: 5 min
- [ ] Build & deploy: 3 min
- [ ] Testing: 5 min
- **Total: ~40 minutes**

---

## Support

Can't find something?
- DEPLOYMENT_GUIDE.md - Detailed steps
- PRODUCTION_NOTES.md - Understanding
- DEPLOYMENT_QUICK_CARD.txt - Quick ref

Error message?
- Check Render logs (dashboard → Logs tab)
- Search error in DEPLOYMENT_GUIDE.md
- Try restarting service

---

**Print this page and check off items as you go!**

**Good luck! You've got this!** 🚀
