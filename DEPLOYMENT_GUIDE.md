# 🚀 Panduan Deployment Dash App

Ada 4 opsi deployment, pilih sesuai kebutuhan:

---

## 📊 **Perbandingan Opsi**

| Platform | Cost | Setup | Kemudahan | Best For |
|----------|------|-------|-----------|----------|
| **Render** | Free/Paid | 5 min | ⭐⭐⭐⭐⭐ | Rekomendasi |
| **Railway** | Paid (mulai $5) | 5 min | ⭐⭐⭐⭐⭐ | Lebih sering pakai |
| **Heroku** | Paid (mulai $7) | 5 min | ⭐⭐⭐⭐⭐ | Legacy |
| **VPS (DigitalOcean)** | Paid ($5+) | 30 min | ⭐⭐⭐ | Full control |
| **Docker + Cloud** | Variable | 60 min | ⭐⭐ | Production-grade |

---

## ✅ **OPSI 1: Render.com (RECOMMENDED - Free/Easiest)**

### **Advantages:**
- ✅ Free tier available (512MB RAM, sleep after 15 min inactive)
- ✅ Automatic GitHub integration
- ✅ Easy setup (5 min)
- ✅ Auto-deploy saat push ke GitHub
- ✅ Custom domain

### **Disadvantages:**
- ⚠️ Free tier = auto-sleep (perlu wait 30s saat pertama kali akses)
- ⚠️ Limited resources

### **Step-by-Step Setup**

#### **1. Persiapan Lokal**

Buat file `runtime.txt` (Python version):
```bash
cd /home/hendra/Documents/TPS/finalProjek
echo "python-3.12.3" > runtime.txt
```

Buat file `Procfile` (how to run app):
```bash
cat > Procfile << 'EOF'
web: gunicorn dash_app_v2:app.server
EOF
```

Update `requirements.txt` (tambah gunicorn):
```bash
# Add gunicorn ke requirements.txt
echo "gunicorn>=20.1.0" >> requirements.txt
```

#### **2. Push ke GitHub**

```bash
git add .
git commit -m "Add deployment files (Procfile, runtime.txt)"
git push origin main
```

#### **3. Deploy ke Render**

1. Buka https://render.com
2. Sign up dengan GitHub account
3. Click "New +" → "Web Service"
4. Connect GitHub repo (finalProjek)
5. Configure:
   - **Name:** simulasi-kurs-rupiah (atau nama lain)
   - **Environment:** Python 3
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn dash_app_v2:app.server`
   - **Plan:** Free (atau Paid untuk better performance)
6. Click "Deploy"

#### **4. Wait & Test**

Tunggu ~5-10 min. Render akan build dan deploy otomatis.

URL akan seperti: `https://simulasi-kurs-rupiah.onrender.com`

---

## 🚂 **OPSI 2: Railway (Paid - Better Performance)**

### **Advantages:**
- ✅ Better performance (1GB RAM free)
- ✅ Easy GitHub integration
- ✅ Affordable ($5-10/bulan untuk production)
- ✅ Good for small projects

### **Step-by-Step Setup**

#### **1. Siapkan sama seperti Render**

Sama seperti di atas: `Procfile`, `runtime.txt`, `requirements.txt`

#### **2. Buat Railway Account**

Buka https://railway.app
Sign up dengan GitHub

#### **3. Deploy**

```bash
# Install Railway CLI (optional, bisa juga via UI)
npm install -g @railway/cli

# Login
railway login

# Deploy
railway up
```

Atau via UI:
1. New Project → GitHub Repo
2. Select repository
3. Select Python environment
4. Railway auto-detect Procfile dan deploy

#### **4. Setup Environment Variables (if needed)**

Di Railway dashboard → Variables:
```
PORT=8050
PYTHONUNBUFFERED=1
```

---

## 🔗 **OPSI 3: Heroku (Legacy but Still Works)**

### **Note:**
Heroku free tier sudah dihapus (Nov 2022), tapi paid tier masih ada.

### **Setup (sama dengan Render/Railway)**

```bash
# Install Heroku CLI
# https://devcenter.heroku.com/articles/heroku-cli

heroku login
heroku create simulasi-kurs-rupiah
git push heroku main
```

---

## 🖥️ **OPSI 4: Self-Hosting pada VPS (Full Control)**

Untuk jika ingin full control atau aplikasi production-grade.

### **Opsi VPS:**
- DigitalOcean ($5/month)
- Linode ($5/month)
- AWS EC2 (free tier 12 bulan)
- Vultr ($2.5/month)

### **Step-by-Step (DigitalOcean Example)**

#### **1. Create Droplet**

- Ubuntu 22.04
- 512 MB RAM (cukup)
- $5/month basic plan

#### **2. SSH ke Droplet**

```bash
ssh root@your_droplet_ip
```

#### **3. Setup Environment**

```bash
# Update system
apt update && apt upgrade -y

# Install Python & dependencies
apt install -y python3 python3-pip python3-venv git nginx supervisor

# Clone repo
cd /home
git clone https://github.com/yourusername/TPS-finalProjek.git
cd TPS-finalProjek

# Create venv
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
pip install gunicorn
```

#### **4. Setup Gunicorn (WSGI Server)**

```bash
# Create systemd service
sudo nano /etc/systemd/system/dash-app.service
```

Paste:
```ini
[Unit]
Description=Dash App Service
After=network.target

[Service]
User=root
WorkingDirectory=/home/TPS-finalProjek
ExecStart=/home/TPS-finalProjek/venv/bin/gunicorn --workers 4 --bind 0.0.0.0:8000 dash_app_v2:app.server

[Install]
WantedBy=multi-user.target
```

Start service:
```bash
sudo systemctl daemon-reload
sudo systemctl start dash-app
sudo systemctl enable dash-app
```

#### **5. Setup Nginx (Reverse Proxy)**

```bash
sudo nano /etc/nginx/sites-available/default
```

Replace dengan:
```nginx
server {
    listen 80 default_server;
    server_name _;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

Restart nginx:
```bash
sudo systemctl restart nginx
```

#### **6. Setup Domain (Optional)**

Point domain ke droplet IP:
```
A record: your-domain.com → xxx.xxx.xxx.xxx
```

#### **7. Setup SSL (Optional but Recommended)**

```bash
apt install certbot python3-certbot-nginx
certbot --nginx -d your-domain.com
```

---

## 🐳 **OPSI 5: Docker + Cloud (Most Professional)**

Untuk deployment yang production-grade.

### **1. Create Dockerfile**

```bash
cat > Dockerfile << 'EOF'
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt gunicorn

COPY . .

CMD ["gunicorn", "--workers=4", "--bind=0.0.0.0:8050", "dash_app_v2:app.server"]
EOF
```

### **2. Create .dockerignore**

```bash
cat > .dockerignore << 'EOF'
venv
.git
__pycache__
*.pyc
.env
EOF
```

### **3. Build & Push ke Docker Hub**

```bash
# Build image
docker build -t yourusername/simulasi-kurs:latest .

# Login ke Docker Hub
docker login

# Push
docker push yourusername/simulasi-kurs:latest
```

### **4. Deploy ke Cloud (Vercel, Railway, AWS, etc)**

Cari "Deploy Docker image" di platform pilihan kamu.

---

## 🔑 **Environment Variables (if needed)**

Kalau punya credentials atau secrets, buat `.env` file:

```bash
cat > .env << 'EOF'
DASH_DEBUG=False
PYTHONUNBUFFERED=1
EOF
```

Jangan push ke GitHub! Add ke `.gitignore`:
```bash
echo ".env" >> .gitignore
```

---

## 📋 **Pre-Deployment Checklist**

```
[ ] requirements.txt sudah updated dengan semua dependencies
[ ] dash_app_v2.py di-test locally (./run_dash.sh works)
[ ] .gitignore includes: venv/, .env, __pycache__
[ ] README.md updated dengan info aplikasi
[ ] Procfile created (untuk Render/Railway/Heroku)
[ ] runtime.txt created (untuk Render/Railway/Heroku)
[ ] GitHub repo public (untuk free tier platforms)
```

---

## 🔄 **Continuous Deployment (Auto-Deploy)**

Dengan GitHub integration, setiap `git push main` otomatis redeploy.

Workflow:
```
1. Make changes locally
2. git commit & git push
3. Platform (Render/Railway) auto-detect changes
4. Auto-build dan auto-deploy
5. Done! (no manual steps)
```

---

## 🎯 **Recommendation**

### **Untuk Student Project:**
→ **Render.com (Free tier)**
- Gratis
- Mudah
- Cukup untuk showcase project

Kekurangan: sleep setelah 15 min inactive

### **Untuk Production/Showcase yang Serius:**
→ **Railway ($5-10/month)**
- Affordable
- Better performance
- Auto-deploy dari GitHub

### **Untuk Full Control & Scaling:**
→ **VPS (DigitalOcean $5/month)**
- Full control
- Bisa optimize lebih
- Bisa host banyak apps sekaligus

---

## 🚨 **Common Issues & Solutions**

### **Issue: "ModuleNotFoundError: No module named 'dash'"**

**Solution:** Pastikan `requirements.txt` punya `dash` dan `pip install -r requirements.txt` dijalankan

```bash
pip install dash dash-bootstrap-components plotly numpy pandas scipy
```

### **Issue: "Port already in use"**

**Solution:** Gunakan environment variable PORT:

Edit `dash_app_v2.py`:
```python
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8050))
    app.run(debug=False, port=port, host='0.0.0.0')
```

### **Issue: "Application takes too long to load"**

**Solution:**
- Reduce default `n_runs` dari 500 ke 250
- Increase worker count di gunicorn
- Upgrade ke paid tier

### **Issue: "Out of memory"**

**Solution:**
- Reduce MC runs
- Add pagination untuk hasil statistik
- Upgrade tier

---

## 📚 **Resources**

- **Render Docs:** https://render.com/docs
- **Railway Docs:** https://docs.railway.app
- **Heroku Docs:** https://devcenter.heroku.com
- **Gunicorn:** https://gunicorn.org
- **Dash Deployment:** https://dash.plotly.com/deployment

---

## ✅ **Summary**

**Pilih 1 dari 5 opsi:**

1. **Render** (Free, 5 min) ← REKOMENDASI PERTAMA
2. **Railway** ($5/mo, 5 min)
3. **Heroku** ($7/mo, 5 min)
4. **VPS** ($5/mo, 30 min setup)
5. **Docker + Cloud** (Variable, 60 min setup)

**Next step:** Pilih platform, ikuti setup guide, deploy! 🚀
