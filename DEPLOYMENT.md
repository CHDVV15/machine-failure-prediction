# Deployment Guide for Render

This guide will walk you through deploying your Machine Failure Prediction web application on Render.

## Prerequisites

- A GitHub/GitLab account
- Your machine learning project ready with all files
- Basic knowledge of Git commands

## Step 1: Prepare Your Local Project

1. **Ensure all files are in place:**
   ```
   machine-failure-prediction/
   ├── app.py
   ├── train_model.py
   ├── templates/index.html
   ├── requirements.txt
   ├── Procfile
   ├── README.md
   ├── .gitignore
   └── data (1).csv
   ```

2. **Test locally first:**
   ```bash
   # Install dependencies
   pip install -r requirements.txt
   
   # Train the model
   python train_model.py
   
   # Run the app
   python app.py
   ```

3. **Verify the app works at http://localhost:5000**

## Step 2: Set Up Git Repository

1. **Initialize Git repository:**
   ```bash
   git init
   git add .
   git commit -m "Initial commit: Machine failure prediction web app"
   ```

2. **Create a new repository on GitHub:**
   - Go to [github.com](https://github.com)
   - Click "New repository"
   - Name it: `machine-failure-prediction`
   - Make it public
   - Don't initialize with README (we already have one)
   - Click "Create repository"

3. **Connect and push to GitHub:**
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/machine-failure-prediction.git
   git branch -M main
   git push -u origin main
   ```

## Step 3: Deploy on Render

1. **Sign up for Render:**
   - Go to [render.com](https://render.com)
   - Click "Get Started for Free"
   - Sign up with your GitHub account

2. **Create a new Web Service:**
   - In your Render dashboard, click "New +"
   - Select "Web Service"
   - Connect your GitHub account if not already connected
   - Select the `machine-failure-prediction` repository

3. **Configure the Web Service:**
   
   **Basic Settings:**
   - **Name**: `machine-failure-prediction` (or your preferred name)
   - **Environment**: `Python 3`
   - **Region**: Choose closest to your users
   - **Branch**: `main`
   - **Root Directory**: Leave empty (default)
   
   **Build & Deploy:**
   - **Build Command**: `pip install -r requirements.txt && python train_model.py`
   - **Start Command**: `gunicorn app:app`
   
   **Advanced Settings:**
   - **Plan**: Free (or choose paid if needed)
   - **Auto-Deploy**: Yes (automatically deploys on git push)

4. **Click "Create Web Service"**

## Step 4: Monitor Deployment

1. **Watch the build process:**
   - Render will start building your application
   - You can see real-time logs in the dashboard
   - The build process typically takes 5-10 minutes

2. **Common build issues and solutions:**
   
   **Issue**: "Module not found" errors
   **Solution**: Ensure all dependencies are in `requirements.txt`
   
   **Issue**: Build timeout
   **Solution**: The free plan has a 15-minute build limit. If training takes too long, consider:
   - Using a pre-trained model
   - Reducing dataset size for training
   - Using a paid plan with longer build times

   **Issue**: Memory errors during training
   **Solution**: The free plan has 512MB RAM. If you need more:
   - Use a smaller dataset for training
   - Optimize your training code
   - Consider a paid plan

## Step 5: Verify Deployment

1. **Check the deployment status:**
   - Green checkmark means successful deployment
   - Click on your service name to see details

2. **Test your application:**
   - Click the provided URL (e.g., `https://your-app.onrender.com`)
   - Test the prediction form
   - Verify all features work correctly

3. **Check logs if needed:**
   - In your service dashboard, go to "Logs" tab
   - Look for any error messages

## Step 6: Custom Domain (Optional)

1. **Add custom domain:**
   - In your service dashboard, go to "Settings" → "Domains"
   - Add your custom domain
   - Follow Render's DNS configuration instructions

## Troubleshooting Common Issues

### Build Failures

1. **Check requirements.txt:**
   - Ensure all dependencies are listed
   - Use compatible versions
   - Remove unnecessary packages

2. **Check file paths:**
   - Ensure `data (1).csv` is in the root directory
   - Verify template directory structure

3. **Memory issues:**
   - Free plan has 512MB RAM limit
   - Consider optimizing your training script

### Runtime Errors

1. **Check application logs:**
   - Go to "Logs" tab in Render dashboard
   - Look for Python error messages

2. **Common runtime issues:**
   - Missing model files (ensure training completes)
   - Port configuration (Render handles this automatically)
   - Environment variables (if needed)

### Performance Issues

1. **Free plan limitations:**
   - 512MB RAM
   - 15-minute build timeout
   - Service sleeps after 15 minutes of inactivity

2. **Solutions:**
   - Upgrade to paid plan for better performance
   - Optimize your code and model
   - Use caching for predictions

## Updating Your Application

1. **Make changes locally**
2. **Test thoroughly**
3. **Commit and push to GitHub:**
   ```bash
   git add .
   git commit -m "Update: [describe your changes]"
   git push origin main
   ```
4. **Render will automatically redeploy**

## Monitoring and Maintenance

1. **Regular checks:**
   - Monitor application performance
   - Check logs for errors
   - Verify predictions are working

2. **Model updates:**
   - Retrain model periodically if needed
   - Update training data
   - Monitor model accuracy

## Cost Considerations

- **Free Plan**: $0/month
  - 512MB RAM
  - 15-minute build timeout
  - Service sleeps after inactivity
  
- **Paid Plans**: Starting at $7/month
  - More RAM and CPU
  - Longer build times
  - Always-on service
  - Custom domains

## Support Resources

- [Render Documentation](https://render.com/docs)
- [Render Community](https://community.render.com)
- [GitHub Issues](https://github.com/YOUR_USERNAME/machine-failure-prediction/issues)

## Next Steps

After successful deployment:

1. **Share your application** with colleagues and stakeholders
2. **Monitor usage** and gather feedback
3. **Iterate and improve** based on user feedback
4. **Consider adding features** like:
   - User authentication
   - Prediction history
   - Data visualization
   - API rate limiting

Congratulations! Your machine learning application is now live on the internet! 🎉
