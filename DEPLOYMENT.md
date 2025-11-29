# Deployment Guide: Quiz Agent on Render

This guide walks you through deploying the Quiz Agent application to Render.

## Prerequisites

- GitHub account
- Render account (sign up at https://render.com)
- Code pushed to GitHub repository

## Step 1: Prepare GitHub Repository

1. **Create .gitignore** (already done)
2. **Commit and push code**:
   ```bash
   git add .
   git commit -m "Initial commit: Quiz Agent application"
   git push origin main
   ```

## Step 2: Create Render Account

1. Go to https://render.com
2. Click "Get Started"
3. Sign up with GitHub (recommended for easy integration)

## Step 3: Create New Web Service

1. Log in to Render dashboard
2. Click "New +" button in top right
3. Select "Web Service"

## Step 4: Connect Repository

1. Click "Connect account" if you haven't connected GitHub
2. Authorize Render to access your GitHub repositories
3. Find and select your `quiz-agent` repository
4. Click "Connect"

## Step 5: Configure Service

Fill in the following settings:

### Basic Settings
- **Name**: `quiz-agent` (or your preferred name)
- **Region**: Select closest to your location (e.g., Singapore, Frankfurt)
- **Branch**: `main`

### Build Settings
- **Runtime**: Select **Docker**
- **Dockerfile Path**: `./Dockerfile` (default)
- **Docker Build Context Directory**: `.` (root)

### Instance Type
- **Plan**: Free (for testing) or Starter ($7/month for better performance)

## Step 6: Environment Variables

Click "Advanced" or scroll to "Environment Variables" section.

Add the following variables:

| Key | Value | Notes |
|-----|-------|-------|
| `AIPROXY_TOKEN` | `AIzaSyC_9tFdCYtzU_7cuJGVeuLC9coCixcBXJM` | Your Gemini API key |
| `EMAIL` | `22f2000647@ds.study.iitm.ac.in` | Your student email |
| `SECRET` | `Procastination` | Your project secret |

**Important**: Do NOT include quotes around the values.

## Step 7: Deploy

1. Click "Create Web Service"
2. Render will start building your Docker image
3. This typically takes 5-10 minutes
4. Watch the logs for any errors

## Step 8: Verify Deployment

Once deployment succeeds, you'll get a URL like: `https://quiz-agent-xxxx.onrender.com`

### Test Health Endpoint

Open in browser or use curl:
```bash
curl https://your-app.onrender.com/health
```

Expected response:
```json
{"status": "healthy"}
```

### Test Task Endpoint

```bash
curl -X POST https://your-app.onrender.com/run \
  -H "Content-Type: application/json" \
  -d '{
    "email": "22f2000647@ds.study.iitm.ac.in",
    "secret": "Procastination",
    "url": "https://tds-llm-analysis.s-anand.net/demo"
  }'
```

Expected response:
```json
{"status": "ok", "message": "Task started"}
```

## Step 9: Monitor Logs

1. In Render dashboard, click on your service
2. Click "Logs" tab
3. You should see the agent processing the quiz in real-time

## Step 10: Run Tests Against Deployed URL

Update `comprehensive_test.py`:
```python
API_URL = "https://your-app.onrender.com"  # Change this line
```

Then run:
```bash
python comprehensive_test.py
```

All 5 tests should pass.

## Troubleshooting

### Build Fails
- Check Dockerfile syntax
- Verify all files are committed to GitHub
- Check Render build logs for specific errors

### Application Crashes
- Check environment variables are set correctly
- View Render logs for error messages
- Ensure Playwright is installing correctly (it's in Dockerfile)

### Timeout Errors
- Free tier has limited resources
- Consider upgrading to Starter plan
- Check if LLM API is responding

### Playwright Issues
- Render automatically installs Chromium via Dockerfile
- Check Dockerfile has `RUN playwright install chromium`
- Verify headless mode is enabled in tools.py

## Free Tier Limitations

Render's free tier:
- ✅ Suitable for testing and demonstration
- ⚠️ Spins down after 15 minutes of inactivity
- ⚠️ Cold start takes 30-60 seconds
- ⚠️ Limited to 512MB RAM

For production, consider Starter plan ($7/month).

## Next Steps

After successful deployment:
1. Copy your deployed URL
2. Test all endpoints
3. Use deployed URL for project submission
4. Include GitHub repository URL in submission

## Support

If you encounter issues:
- Check Render documentation: https://render.com/docs
- Review Render logs for detailed error messages
- Ensure all environment variables are set correctly
