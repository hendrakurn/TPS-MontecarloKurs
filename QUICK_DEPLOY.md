# ⚡ Quick Deploy - 3 Menit ke Production

## 🎯 Pilihan Tercepat: Render.com (Free)

### **Step 1: Push ke GitHub**

```bash
cd /home/hendra/Documents/TPS/finalProjek

git status
git add .
git commit -m "Deploy files: Procfile, runtime.txt, gunicorn"
git push origin main
```

### **Step 2: Render Setup**

1. Buka https://render.com
2. Sign up/Login dengan GitHub
3. Click "New +" → "Web Service"
4. Connect ke repo `TPS-finalProjek`
5. Fill form:
   - **Name:** `simulasi-kurs-rupiah`
   - **Environment:** Python 3
   - **Region:** Singapore atau closest
   - **Branch:** main
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn dash_app_v2:app.server`
6. Click "Create Web Service"
7. **Wait 5-10 min untuk build**

### **Step 3: Done! 🎉**

URL akan diberikan, contoh:
```
https://simulasi-kurs-rupiah.onrender.com
```

---

## ⚙️ File yang Sudah Siap

```
✅ Procfile        → How to run (gunicorn)
✅ runtime.txt     → Python version (3.12.3)
✅ requirements.txt → Dependencies + gunicorn
✅ dash_app_v2.py  → App yang support deployment
```

**SEMUANYA SUDAH SIAP DEPLOY!** Tinggal push ke GitHub dan connect di Render.

---

## 📱 Testing Sebelum Deploy

```bash
# Test locally dengan gunicorn
source venv/bin/activate
gunicorn dash_app_v2:app.server --bind 0.0.0.0:8050
```

Buka http://localhost:8050 → should work!

---

## 🔄 Auto-Deploy

Setelah connected ke GitHub:
- Setiap `git push main` → auto-redeploy
- Tidak perlu manual redeploy
- Bisa monitor progress di Render dashboard

---

## 💰 Alternatives (jika Render tidak cocok)

| Platform | Cost | Setup Time |
|----------|------|-----------|
| Render | Free | 5 min |
| Railway | $5/mo | 5 min |
| Heroku | $7/mo | 5 min |
| DigitalOcean | $5/mo | 30 min |

Lihat `DEPLOYMENT_GUIDE.md` untuk detail semua opsi.

---

## ⚠️ Common Issues

### "Can't connect to GitHub"
→ Make sure repository is PUBLIC

### "Build failed: ModuleNotFoundError"
→ Check `requirements.txt` sudah punya semua dependencies

### "Page takes too long to load" (Free tier Render)
→ Normal, free tier sleep setelah 15min. Tunggu 30s saat first access.

---

## ✅ Checklist Deployment

```
[ ] Code sudah di-commit (git status = clean)
[ ] Push ke GitHub (git push origin main)
[ ] Render.com sign up selesai
[ ] Web Service connected ke repo
[ ] Build selesai (check Render dashboard)
[ ] URL accessible
[ ] App works (bisa lihat Tab 1, 2, 3, 4)
```

---

**Sudah siap? Push dan deploy!** 🚀
