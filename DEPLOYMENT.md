# TrashBOT Deployment Guide

## 🚀 Quick Deployment Options

### Option 1: Free Cloud Platforms (Recommended)

#### Backend - Render.com
1. **Push to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Ready for deployment"
   git branch -M main
   git remote add origin https://github.com/yourusername/trashbot.git
   git push -u origin main
   ```

2. **Deploy Backend**
   - Go to [render.com](https://render.com)
   - Click "New" → "Web Service"
   - Connect your GitHub repo
   - **Root Directory**: `backend`
   - **Runtime**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python app.py`
   - **Instance Type**: Free

3. **Deploy Frontend**
   ```bash
   cd TrashBOT/email-spam-classifier
   # Update .env with your backend URL
   echo "REACT_APP_API_URL=https://your-app.onrender.com" > .env
   npx vercel --prod
   ```

#### Frontend - Vercel
Your frontend is already configured! Just run:
```bash
cd TrashBOT/email-spam-classifier
npx vercel --prod
```

### Option 2: Railway.app (All-in-One)

1. **Go to [railway.app](https://railway.app)**
2. **Connect GitHub**
3. **Select Repository**
4. **Add Environment Variables**:
   - `PORT`: `5000`
5. **Deploy**

### Option 3: Docker Deployment

#### Local Docker
```bash
# Build and run
docker-compose up --build

# Access:
# Frontend: http://localhost:3000
# Backend: http://localhost:5000
```

#### Production Docker
```bash
# Build images
docker build -t trashbot-backend ./backend
docker build -t trashbot-frontend ./TrashBOT/email-spam-classifier

# Run containers
docker run -d -p 5000:5000 trashbot-backend
docker run -d -p 80:80 trashbot-frontend
```

### Option 4: VPS Deployment

#### Server Setup (Ubuntu)
```bash
# Update server
sudo apt update && sudo apt upgrade -y

# Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# Install Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/download/v2.20.0/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose

# Clone repo
git clone https://github.com/yourusername/trashbot.git
cd trashbot

# Deploy
docker-compose up -d
```

## 🔧 Configuration

### Environment Variables

#### Backend (.env)
```env
FLASK_ENV=production
PORT=5000
```

#### Frontend (.env)
```env
REACT_APP_API_URL=https://your-backend-url.com
```

## 🌐 Domain Setup

### Custom Domain (Vercel)
1. Go to Vercel dashboard
2. Click "Domains"
3. Add your custom domain
4. Update DNS records

### Custom Domain (Render)
1. Go to Render dashboard
2. Click "Custom Domains"
3. Add your domain
4. Update DNS records

## 🔒 SSL/HTTPS

All platforms provide free SSL certificates:
- **Vercel**: Automatic
- **Render**: Automatic
- **Railway**: Automatic
- **Docker**: Use Let's Encrypt with Nginx

## 📊 Monitoring

### Health Checks
- Backend: `GET /health`
- Frontend: Automatic uptime monitoring

### Logs
- **Vercel**: Dashboard → Logs
- **Render**: Dashboard → Logs
- **Railway**: Dashboard → Logs

## 🔄 CI/CD

### GitHub Actions (Optional)
```yaml
# .github/workflows/deploy.yml
name: Deploy
on:
  push:
    branches: [main]
jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Deploy to Render
        uses: johnbeynon/render-deploy-action@v0.0.2
        with:
          service-id: your-service-id
          api-key: ${{ secrets.RENDER_API_KEY }}
```

## 🐛 Troubleshooting

### Common Issues

1. **CORS Errors**
   - Ensure backend URL is correct
   - Check Flask-CORS is enabled

2. **Build Failures**
   - Verify all dependencies in requirements.txt
   - Check Python version compatibility

3. **API Connection**
   - Ensure backend is running
   - Check firewall settings
   - Verify environment variables

4. **Deployment Errors**
   - Check logs in platform dashboard
   - Verify file structure
   - Ensure all required files are committed

### Performance Tips

1. **Backend**
   - Use Gunicorn for production
   - Enable caching
   - Optimize model size

2. **Frontend**
   - Enable gzip compression
   - Use CDN for static assets
   - Implement lazy loading

## 📱 Mobile App (Optional)

For mobile deployment, consider:
- **React Native**: Cross-platform mobile app
- **PWA**: Progressive Web App
- **Flutter**: Google's mobile framework

## 💰 Cost Breakdown

### Free Tier Limits
- **Render**: 750 hours/month, 100GB bandwidth
- **Vercel**: 100GB bandwidth, 100 builds/month
- **Railway**: $5/month after free credits

### Paid Plans
- **Render**: $7/month (basic)
- **Vercel**: $20/month (pro)
- **Railway**: $5-20/month (scale)

## 🎯 Production Checklist

- [ ] Environment variables configured
- [ ] HTTPS enabled
- [ ] Health checks working
- [ ] Monitoring set up
- [ ] Backup strategy
- [ ] Error logging
- [ ] Performance optimization
- [ ] Security headers
- [ ] Rate limiting
- [ ] Database backups (if applicable)
