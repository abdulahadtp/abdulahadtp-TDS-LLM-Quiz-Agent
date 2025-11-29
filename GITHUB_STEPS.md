# GitHub Deployment Steps

## Step 1: Create GitHub Repository

Go to GitHub and create a new repository:
1. Go to: https://github.com/new
2. Repository name: `quiz-agent-tds` (or your preferred name)
3. Description: "LLM-powered autonomous quiz solver for IIT Madras TDS Project 2"
4. **Important**: Make it **Public** (required for submission)
5. Do NOT initialize with README, .gitignore, or license (we already have these)
6. Click "Create repository"

## Step 2: Remove Old Remote (if exists)

```bash
git remote remove origin
```

## Step 3: Add New Remote

Replace `REPO_NAME` with your actual repository name:

```bash
git remote add origin https://github.com/abdulahadtp/REPO_NAME.git
```

Example if you named it `quiz-agent-tds`:
```bash
git remote add origin https://github.com/abdulahadtp/quiz-agent-tds.git
```

## Step 4: Commit All Files

```bash
git add .
git commit -m "Initial commit: Quiz Agent application with comprehensive testing"
```

## Step 5: Push to GitHub

```bash
git branch -M main
git push -u origin main
```

## Step 6: Verify on GitHub

Open your repository URL:
```
https://github.com/abdulahadtp/REPO_NAME
```

You should see all your files there!

## Next: Deploy to Render

After GitHub push succeeds, we'll deploy to Render:
1. Go to https://render.com
2. Create Web Service
3. Connect your GitHub repository
4. Configure environment variables
5. Deploy!
