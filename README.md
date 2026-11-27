# 🛡️ NIKHILH4X Garena Bind Tools

> Modern Cyber Suite & Security Command Center for Free Fire and Garena Account Bind Management.

---

## ⚡ Features
- 🔓 **Cancel Bind**: Cancel pending account bind requests using `access_token` and VIP API Key.
- 📧 **Single Unsubscribe**: Direct Garena SSO Register OTP verification code request.
- 📧 **Double Unsubscribe**: Secure account unbind feature.
- 🔄 **Change Bind**: 5-step wizard to change bound email addresses.
- ❌ **Unbind Email**: 3-step wizard to unlink bound email addresses.
- ➕ **Add Bind**: 3-step wizard to add new bound email addresses.
- ℹ️ **Bind Info**: Retrieve account bind status and security information.
- 📱 **Platform Info**: Inspect bound social platforms (FB, Google, VK, etc.).
- 🚫 **Revoke Token**: Invalidate and logout session access tokens.
- 👤 **Player Info**: Query player details and account stats by UID.
- 🛡️ **Ban Check**: Check real-time Free Fire account anti-cheat ban status.

---

## 🚀 Quick Start (Local Run)

1. **Clone or Extract the Project:**
   ```bash
   cd nikhilh4x-garena-bind-tools
   ```

2. **Run the Server:**
   ```bash
   python3 server.py
   ```

3. **Open in Browser:**
   Go to: `http://127.0.0.1:8080/`

---

## 🌐 Deploy to Render

This project is pre-configured for **Render** with:
- `Procfile`
- `render.yaml`
- `app.py` & `main.py`
- `requirements.txt`

1. Push this repository to GitHub.
2. In Render, create a new **Web Service** and connect this repository.
3. Set **Start Command**: `python3 server.py`
4. Set **Build Command**: `pip install -r requirements.txt`
5. Select **Free** plan and deploy!

---

## 🔑 Access Keys

Access keys are configured in `keys_db.json`.
- **Permanent Master Key:** `GBIND-PERM-8899` (Never expires)

---

## 💬 Contact & Support
- **Telegram Admin:** [@nikhilh4xx](https://t.me/nikhilh4xx)
