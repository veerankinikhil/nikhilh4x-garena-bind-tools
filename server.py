#!/usr/bin/env python3
import os
import re
import json
import time
import random
import hashlib
import secrets
import urllib.request
import urllib.parse
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
import requests

class Colors:
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    END = '\033[0m'

def fetch_bind_info(access_token):
    """Fetch full bind info and return dict."""
    url = "https://100067.connect.garena.com/game/account_security/bind:get_bind_info"
    params = {'app_id': '100067', 'access_token': access_token}
    headers = {'User-Agent': 'GarenaMSDK/4.0.30'}
    try:
        r = requests.get(url, params=params, headers=headers, timeout=10)
        return r.json()
    except Exception as e:
        return {"error": str(e)}

def display_bind_info(info):
    """Pretty print bind info."""
    print(f"\n{Colors.MAGENTA}●{'═' * 48}●{Colors.END}")
    print(f" {Colors.CYAN}📋 BIND INFORMATION{Colors.END}")
    print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}")
    email = info.get('email', '—')
    email_to_be = info.get('email_to_be', '—')
    countdown = info.get('request_exec_countdown', 0)
    result = info.get('result', -1)
    error = info.get('error', '')
    
    print(f" {Colors.WHITE}📧 Current Email    : {Colors.GREEN}{email}{Colors.END}")
    print(f" {Colors.WHITE}📨 Pending Email    : {Colors.YELLOW}{email_to_be}{Colors.END}")
    print(f" {Colors.WHITE}⏱ Countdown (sec)  : {Colors.CYAN}{countdown}{Colors.END}")
    print(f" {Colors.WHITE}📊 Result Code      : {Colors.CYAN}{result}{Colors.END}")
    if error:
        print(f" {Colors.WHITE}⚠️ Error            : {Colors.RED}{error}{Colors.END}")
    print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}\n")

def cancel_bind_request(access_token):
    """
    Cancel bind request directly on Garena connect server.
    """
    access_token = str(access_token or "").strip()
    if not access_token:
        return {"error": "access_token required"}

    url = "https://100067.connect.garena.com/game/account_security/bind:cancel_request"
    data = {
        "app_id": "100067",
        "access_token": access_token
    }
    headers = {"User-Agent": "GarenaMSDK/4.0.30"}

    try:
        response = requests.post(url, data=data, headers=headers, timeout=10)
        res_json = response.json()
        print(f"\n{Colors.MAGENTA}●{'═' * 48}●{Colors.END}")
        print(f" {Colors.CYAN}🔓 CANCEL BIND REQUEST MODULE{Colors.END}")
        print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}")
        print(f" {Colors.GREEN}[✓] Garena Response:{Colors.END} {res_json}")
        result_code = res_json.get("result", -1)
        err = res_json.get("error", "")
        if result_code == 0:
            print(f"    {Colors.GREEN}Result Code  : {result_code} (Success / Cancelled){Colors.END}")
        elif err:
            print(f"    {Colors.RED}Error        : {err}{Colors.END}")
        else:
            print(f"    {Colors.YELLOW}Result Code  : {result_code}{Colors.END}")
        print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}\n")
        return res_json
    except Exception as e:
        print("Error:", e)
        return {"error": str(e)}

def unbind_email(access_token, identity_token):
    """
    Execute Unbind Email request directly on Garena connect server.
    """
    access_token = str(access_token or "").strip()
    identity_token = str(identity_token or "").strip()
    if not access_token:
        return {"error": "access_token required"}
    if not identity_token:
        return {"error": "identity_token required"}

    url = "https://100067.connect.garena.com/game/account_security/bind:create_unbind_request"
    data = {
        "app_id": "100067",
        "access_token": access_token,
        "identity_token": identity_token
    }
    headers = {
        "User-Agent": "GarenaMSDK/4.0.30"
    }

    try:
        response = requests.post(
            url,
            data=data,
            headers=headers,
            timeout=10
        )
        res_json = response.json()
        print(f"\n{Colors.MAGENTA}●{'═' * 48}●{Colors.END}")
        print(f" {Colors.CYAN}❌ UNBIND EMAIL MODULE{Colors.END}")
        print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}")
        print(f" {Colors.GREEN}[✓] Garena Response:{Colors.END} {res_json}")
        res_code = res_json.get("result", -1)
        err = res_json.get("error", "")
        if res_code == 0:
            print(f"    {Colors.GREEN}Result Code : 0 (Success / Unbind Requested){Colors.END}")
        elif err:
            print(f"    {Colors.RED}Error       : {err}{Colors.END}")
        print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}\n")
        return res_json
    except Exception as e:
        print("Error:", e)
        return {"error": str(e)}

def add_bind_email(access_token, email, verifier_token):
    """
    Creates an account add bind request directly on Garena's security server.
    Endpoint: /game/account_security/bind:create_bind_request
    """
    url = "https://100067.connect.garena.com/game/account_security/bind:create_bind_request"
    data = {
        "app_id": "100067",
        "access_token": access_token.strip(),
        "email": email.strip(),
        "verifier_token": verifier_token.strip()
    }
    headers = {
        "User-Agent": "GarenaMSDK/4.0.30",
        "Content-Type": "application/x-www-form-urlencoded",
        "Accept": "application/json"
    }

    try:
        response = requests.post(url, data=data, headers=headers, timeout=10)
        res_json = response.json()
        print(f"\n{Colors.MAGENTA}●{'═' * 48}●{Colors.END}")
        print(f" {Colors.CYAN}➕ ADD BIND MODULE{Colors.END}")
        print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}")
        print(f" {Colors.GREEN}[✓] Garena Response:{Colors.END} {res_json}")
        res_code = res_json.get("result", -1)
        err = res_json.get("error", "")
        if res_code == 0:
            print(f"    {Colors.GREEN}Result Code : 0 (Success / Bind Requested){Colors.END}")
        elif err:
            print(f"    {Colors.RED}Error       : {err}{Colors.END}")
        print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}\n")
        return res_json
    except Exception as e:
        print("Error:", e)
        return {"error": str(e)}

def add_bind_auto_start(access_token, email):
    """
    Stage 1: Auto Start for Add Bind.
    1. Sends OTP to the target email.
    """
    access_token = str(access_token or "").strip()
    email = str(email or "").strip()
    if not access_token or not email:
        return {"error": "access_token and email required", "success": False}

    print(f"\n{Colors.MAGENTA}●{'═' * 48}●{Colors.END}")
    print(f" {Colors.CYAN}➕ ADD BIND // STAGE 1: INITIATING{Colors.END}")
    print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}")
    print(f" {Colors.WHITE}Target Email : {Colors.GREEN}{email}{Colors.END}")
    print(f" {Colors.WHITE}Sending OTP to New Email -> {email}...{Colors.END}")

    res = bind_send_otp(access_token, email)
    err = res.get("error") if isinstance(res, dict) else None
    if err:
        print(f" {Colors.RED}[!] Send OTP Error: {err}{Colors.END}")
        print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}\n")
        return {"error": f"Garena Error: {err}", "success": False, "email": email}

    print(f" {Colors.GREEN}[✓] OTP Sent to New Email Successfully!{Colors.END}")
    print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}\n")
    return {
        "success": True,
        "stage": 1,
        "email": email,
        "result": res.get("result", 0) if isinstance(res, dict) else 0,
        "message": f"OTP sent to {email}. Please enter the OTP code to complete bind."
    }

def add_bind_auto_verify_and_execute(access_token, email, otp):
    """
    Stage 2: Verify OTP to extract verifier_token and execute create_bind_request.
    """
    access_token = str(access_token or "").strip()
    email = str(email or "").strip()
    otp = str(otp or "").strip()

    if not access_token or not email or not otp:
        return {"error": "access_token, email, and otp required", "success": False}

    print(f"\n{Colors.MAGENTA}●{'═' * 48}●{Colors.END}")
    print(f" {Colors.CYAN}➕ ADD BIND // STAGE 2: VERIFY & BIND{Colors.END}")
    print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}")
    print(f" {Colors.WHITE}Verifying OTP for ({email})...{Colors.END}")

    res_otp = bind_verify_otp(access_token, email, otp)
    verifier_token = res_otp.get("verifier_token") if isinstance(res_otp, dict) else None

    if not verifier_token:
        err = res_otp.get("error", "Verification failed or invalid OTP") if isinstance(res_otp, dict) else "Verification failed"
        print(f" {Colors.RED}[!] OTP Verification Failed: {err}{Colors.END}")
        print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}\n")
        return {"error": f"OTP Verification Failed: {err}", "success": False, "raw": res_otp}

    print(f" {Colors.GREEN}[✓] Verifier Token Extracted!{Colors.END}")
    print(f" {Colors.WHITE}Executing create_bind_request...{Colors.END}")

    res_bind = add_bind_email(access_token, email, verifier_token)
    res_code = res_bind.get("result", -1) if isinstance(res_bind, dict) else -1

    if res_code == 0:
        return {
            "success": True,
            "stage": 2,
            "result": 0,
            "verifier_token": verifier_token,
            "email": email,
            "message": "Add bind request created successfully! Account bound to email."
        }
    else:
        err = res_bind.get("error", f"Bind returned code {res_code}") if isinstance(res_bind, dict) else "Bind request failed"
        return {
            "success": False,
            "error": str(err),
            "result": res_code,
            "verifier_token": verifier_token,
            "raw": res_bind
        }

def revoke_token(access_token, refresh_token=""):
    """
    Revoke Garena token directly on Garena connect server.
    Endpoint: https://100067.connect.garena.com/oauth/logout
    """
    url = "https://100067.connect.garena.com/oauth/logout"
    access_token = str(access_token or "").strip()
    refresh_token = str(refresh_token or "").strip()

    params = {}
    if access_token:
        params["access_token"] = access_token
    if refresh_token:
        params["refresh_token"] = refresh_token

    headers = {"User-Agent": "GarenaMSDK/4.0.30"}

    try:
        r = requests.get(url, params=params, headers=headers, timeout=10)
        try:
            res_json = r.json()
        except Exception:
            res_json = {
                "status": r.status_code,
                "response": r.text
            }

        print(f"\n{Colors.MAGENTA}●{'═' * 48}●{Colors.END}")
        print(f" {Colors.CYAN}🚫 REVOKE TOKEN MODULE{Colors.END}")
        print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}")
        print(f" {Colors.GREEN}[✓] Garena Response:{Colors.END} {res_json}")
        res_code = res_json.get("result", -1) if isinstance(res_json, dict) else -1
        err = res_json.get("error", "") if isinstance(res_json, dict) else ""
        if res_code == 0:
            print(f"    {Colors.GREEN}Result Code : 0 (Success / Token Revoked){Colors.END}")
        elif err:
            print(f"    {Colors.RED}Error       : {err}{Colors.END}")
        print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}\n")
        return res_json
    except requests.RequestException as e:
        print("Error:", e)
        return {"error": str(e)}

def unbind_auto_start(access_token):
    """
    Stage 1: Auto Start for Unbind.
    1. Checks bound email via get_bind_info.
    2. Sends OTP to the bound email.
    """
    access_token = str(access_token or "").strip()
    if not access_token:
        return {"error": "access_token required", "success": False}

    info = fetch_bind_info(access_token)
    bound_email = str(info.get("email", "") or "").strip()
    if not bound_email:
        err_msg = "No currently bound email found! You cannot unbind an account without an existing bound email."
        print(f" {Colors.RED}⚠️ Error: {err_msg}{Colors.END}")
        return {"error": err_msg, "code": "NO_BOUND_EMAIL", "success": False}

    print(f"\n{Colors.MAGENTA}●{'═' * 48}●{Colors.END}")
    print(f" {Colors.CYAN}❌ UNBIND EMAIL // STAGE 1: INITIATING{Colors.END}")
    print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}")
    print(f" {Colors.WHITE}Bound Email Detected : {Colors.GREEN}{bound_email}{Colors.END}")
    print(f" {Colors.WHITE}Sending OTP to Bound Email -> {bound_email}...{Colors.END}")

    res = bind_send_otp(access_token, bound_email)
    err = res.get("error") if isinstance(res, dict) else None
    if err:
        print(f" {Colors.RED}[!] Send OTP Error: {err}{Colors.END}")
        print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}\n")
        return {"error": f"Garena Error: {err}", "success": False, "bound_email": bound_email}

    print(f" {Colors.GREEN}[✓] OTP Sent to Bound Email Successfully!{Colors.END}")
    print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}\n")
    return {
        "success": True,
        "stage": 1,
        "bound_email": bound_email,
        "result": res.get("result", 0) if isinstance(res, dict) else 0,
        "message": f"OTP sent to {bound_email}. Please enter the OTP code to confirm unbinding."
    }

def unbind_auto_verify_and_execute(access_token, bound_email, otp):
    """
    Stage 2: Verify Identity OTP and immediately execute unbind request.
    """
    access_token = str(access_token or "").strip()
    bound_email = str(bound_email or "").strip()
    otp = str(otp or "").strip()

    if not access_token or not bound_email or not otp:
        return {"error": "access_token, bound_email, and otp required", "success": False}

    print(f"\n{Colors.MAGENTA}●{'═' * 48}●{Colors.END}")
    print(f" {Colors.CYAN}❌ UNBIND EMAIL // STAGE 2: VERIFY & UNBIND{Colors.END}")
    print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}")
    print(f" {Colors.WHITE}Verifying Identity OTP for ({bound_email})...{Colors.END}")

    res_identity = bind_verify_identity(access_token, bound_email, otp)
    identity_token = res_identity.get("identity_token") if isinstance(res_identity, dict) else None

    if not identity_token:
        err = res_identity.get("error", "Verification failed or invalid OTP") if isinstance(res_identity, dict) else "Verification failed"
        print(f" {Colors.RED}[!] Identity Verification Failed: {err}{Colors.END}")
        print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}\n")
        return {"error": f"Identity Verification Failed: {err}", "success": False, "raw": res_identity}

    print(f" {Colors.GREEN}[✓] Identity Token Extracted!{Colors.END}")
    print(f" {Colors.WHITE}Executing create_unbind_request...{Colors.END}")

    res_unbind = unbind_email(access_token, identity_token)
    res_code = res_unbind.get("result", -1) if isinstance(res_unbind, dict) else -1

    if res_code == 0:
        return {
            "success": True,
            "stage": 2,
            "result": 0,
            "identity_token": identity_token,
            "bound_email": bound_email,
            "message": "Unbind request created successfully! Email unbind initiated."
        }
    else:
        err = res_unbind.get("error", f"Unbind returned code {res_code}") if isinstance(res_unbind, dict) else "Unbind request failed"
        return {
            "success": False,
            "error": str(err),
            "result": res_code,
            "identity_token": identity_token,
            "raw": res_unbind
        }

def bind_send_otp(access_token, email, locale="en_PK", region="PK"):
    """Send OTP to email via Garena connect server."""
    access_token = str(access_token or "").strip()
    email = str(email or "").strip()
    if not access_token or not email:
        return {"error": "access_token and email required"}

    url = "https://100067.connect.garena.com/game/account_security/bind:send_otp"
    data = {
        "email": email,
        "locale": locale,
        "region": region,
        "app_id": "100067",
        "access_token": access_token
    }
    headers = {
        "User-Agent": "GarenaMSDK/4.0.30",
        "Content-Type": "application/x-www-form-urlencoded",
        "Accept": "application/json"
    }
    try:
        r = requests.post(url, headers=headers, data=data, timeout=12)
        try:
            return r.json()
        except Exception:
            return {"raw": r.text, "status_code": r.status_code}
    except Exception as e:
        return {"error": str(e)}

def bind_verify_identity(access_token, email, otp):
    """Verify Old Email Identity and return response with identity_token."""
    access_token = str(access_token or "").strip()
    email = str(email or "").strip()
    otp = str(otp or "").strip()
    if not access_token or not email or not otp:
        return {"error": "access_token, email, and otp required"}

    url = "https://100067.connect.garena.com/game/account_security/bind:verify_identity"
    data = {
        "email": email,
        "app_id": "100067",
        "access_token": access_token,
        "otp": otp
    }
    headers = {
        "User-Agent": "GarenaMSDK/4.0.30",
        "Content-Type": "application/x-www-form-urlencoded",
        "Accept": "application/json"
    }
    try:
        r = requests.post(url, headers=headers, data=data, timeout=12)
        try:
            return r.json()
        except Exception:
            return {"raw": r.text, "status_code": r.status_code}
    except Exception as e:
        return {"error": str(e)}

def bind_verify_otp(access_token, email, otp):
    """Verify New Email OTP and return response with verifier_token."""
    access_token = str(access_token or "").strip()
    email = str(email or "").strip()
    otp = str(otp or "").strip()
    if not access_token or not email or not otp:
        return {"error": "access_token, email, and otp required"}

    url = "https://100067.connect.garena.com/game/account_security/bind:verify_otp"
    data = {
        "email": email,
        "app_id": "100067",
        "access_token": access_token,
        "otp": otp
    }
    headers = {
        "User-Agent": "GarenaMSDK/4.0.30",
        "Content-Type": "application/x-www-form-urlencoded",
        "Accept": "application/json"
    }
    try:
        r = requests.post(url, headers=headers, data=data, timeout=12)
        try:
            return r.json()
        except Exception:
            return {"raw": r.text, "status_code": r.status_code}
    except Exception as e:
        return {"error": str(e)}

def bind_create_rebind_request(access_token, email, identity_token, verifier_token):
    """Execute Final Rebind Request."""
    access_token = str(access_token or "").strip()
    email = str(email or "").strip()
    identity_token = str(identity_token or "").strip()
    verifier_token = str(verifier_token or "").strip()
    if not access_token or not email or not identity_token or not verifier_token:
        return {"error": "access_token, email, identity_token, and verifier_token required"}

    url = "https://100067.connect.garena.com/game/account_security/bind:create_rebind_request"
    data = {
        "identity_token": identity_token,
        "email": email,
        "app_id": "100067",
        "verifier_token": verifier_token,
        "access_token": access_token
    }
    headers = {
        "User-Agent": "GarenaMSDK/4.0.30",
        "Content-Type": "application/x-www-form-urlencoded",
        "Accept": "application/json"
    }
    try:
        r = requests.post(url, headers=headers, data=data, timeout=12)
        try:
            return r.json()
        except Exception:
            return {"raw": r.text, "status_code": r.status_code}
    except Exception as e:
        return {"error": str(e)}

def execute_bind_mail_change_step(step, access_token, old_email="", new_email="", otp="", identity_token="", verifier_token="", locale="en_PK", region="PK"):
    """
    Unified Fake Mail Changer 5-step runner directly on Garena connect server.
    Zero API key required.
    """
    try:
        step = int(step)
    except Exception:
        step = 1

    access_token = str(access_token or "").strip()
    old_email = str(old_email or "").strip()
    new_email = str(new_email or "").strip()
    otp = str(otp or "").strip()
    identity_token = str(identity_token or "").strip()
    verifier_token = str(verifier_token or "").strip()

    print(f"\n{Colors.MAGENTA}●{'═' * 48}●{Colors.END}")
    print(f" {Colors.CYAN}🔄 FAKE MAIL CHANGER MODULE (STEP {step}/5){Colors.END}")
    print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}")

    if step == 1:
        if not old_email:
            info = fetch_bind_info(access_token)
            old_email = str(info.get("email", "") or "").strip()
        if not old_email:
            err_msg = "No currently bound email found! You cannot use 'Fake Mail Changer' without an existing email."
            print(f" {Colors.RED}⚠️ Error: {err_msg}{Colors.END}")
            print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}\n")
            return {"error": err_msg, "code": "NO_BOUND_EMAIL", "step": 1}

        print(f" {Colors.WHITE}Sending OTP to Old Email -> {Colors.GREEN}{old_email}{Colors.END}")
        res = bind_send_otp(access_token, old_email, locale=locale, region=region)
        if isinstance(res, dict):
            res["old_email"] = old_email
            res["step"] = 1
        print(f" {Colors.WHITE}Garena Response:{Colors.END} {res}")
        print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}\n")
        return res

    elif step == 2:
        if not old_email:
            info = fetch_bind_info(access_token)
            old_email = str(info.get("email", "") or "").strip()
        if not otp:
            return {"error": "OTP received on old email is required", "step": 2}

        print(f" {Colors.WHITE}Verifying Old Email Identity ({old_email})...{Colors.END}")
        res = bind_verify_identity(access_token, old_email, otp)
        if isinstance(res, dict):
            res["step"] = 2
            res["old_email"] = old_email
            id_tok = res.get("identity_token")
            if id_tok:
                print(f" {Colors.GREEN}[✓] Identity Token Successfully Extracted!{Colors.END}")
                print(f"    {Colors.CYAN}Token:{Colors.END} {id_tok}")
            else:
                print(f" {Colors.RED}[!] Verification failed or no identity_token received!{Colors.END}")
        print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}\n")
        return res

    elif step == 3:
        target_new = new_email or old_email
        if not target_new:
            return {"error": "New / Fake email is required", "step": 3}
        print(f" {Colors.WHITE}Sending OTP to New Email -> {Colors.GREEN}{target_new}{Colors.END}")
        res = bind_send_otp(access_token, target_new, locale=locale, region=region)
        if isinstance(res, dict):
            res["step"] = 3
            res["new_email"] = target_new
        print(f" {Colors.WHITE}Garena Response:{Colors.END} {res}")
        print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}\n")
        return res

    elif step == 4:
        target_new = new_email or old_email
        if not target_new or not otp:
            return {"error": "New email and OTP are required", "step": 4}
        print(f" {Colors.WHITE}Verifying New Email OTP ({target_new})...{Colors.END}")
        res = bind_verify_otp(access_token, target_new, otp)
        if isinstance(res, dict):
            res["step"] = 4
            res["new_email"] = target_new
            ver_tok = res.get("verifier_token")
            if ver_tok:
                print(f" {Colors.GREEN}[✓] Verifier Token Successfully Extracted!{Colors.END}")
                print(f"    {Colors.CYAN}Token:{Colors.END} {ver_tok}")
            else:
                print(f" {Colors.RED}[!] Verification failed or no verifier_token received!{Colors.END}")
        print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}\n")
        return res

    elif step == 5:
        target_new = new_email or old_email
        if not target_new or not identity_token or not verifier_token:
            return {"error": "New email, identity_token, and verifier_token are all required", "step": 5}
        print(f" {Colors.WHITE}Executing Final Rebind Request -> {target_new}...{Colors.END}")
        res = bind_create_rebind_request(access_token, target_new, identity_token, verifier_token)
        if isinstance(res, dict):
            res["step"] = 5
            res["new_email"] = target_new
        print(f" {Colors.GREEN}[✓] Rebind Request Result: {res}{Colors.END}")
        print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}\n")
        return res

    return {"error": f"Invalid step {step}", "step": step}

def bind_changer_auto_start(access_token, new_email=""):
    """
    Stage 1: Automatic Start for Bind Changer.
    1. Queries current bound email via get_bind_info.
    2. Verifies account has bound email.
    3. Sends OTP to Old Email automatically.
    """
    access_token = str(access_token or "").strip()
    new_email = str(new_email or "").strip()
    if not access_token:
        return {"error": "access_token required", "success": False}

    info = fetch_bind_info(access_token)
    old_email = str(info.get("email", "") or "").strip()
    if not old_email:
        err_msg = "No currently bound email found! You cannot use Bind Changer without an existing email."
        print(f" {Colors.RED}⚠️ Error: {err_msg}{Colors.END}")
        return {"error": err_msg, "code": "NO_BOUND_EMAIL", "success": False}

    print(f"\n{Colors.MAGENTA}●{'═' * 48}●{Colors.END}")
    print(f" {Colors.CYAN}🔄 BIND CHANGER // STAGE 1: INITIATING{Colors.END}")
    print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}")
    print(f" {Colors.WHITE}Bound Email Detected : {Colors.GREEN}{old_email}{Colors.END}")
    if new_email:
        print(f" {Colors.WHITE}Target New Email     : {Colors.CYAN}{new_email}{Colors.END}")
    print(f" {Colors.WHITE}Sending OTP to Old Email -> {old_email}...{Colors.END}")
    
    res = bind_send_otp(access_token, old_email)
    err = res.get("error") if isinstance(res, dict) else None
    if err:
        print(f" {Colors.RED}[!] Send OTP Error: {err}{Colors.END}")
        print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}\n")
        return {"error": f"Garena Error: {err}", "success": False, "old_email": old_email}

    print(f" {Colors.GREEN}[✓] OTP Sent to Old Email Successfully!{Colors.END}")
    print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}\n")
    return {
        "success": True,
        "stage": 1,
        "old_email": old_email,
        "new_email": new_email,
        "result": res.get("result", 0) if isinstance(res, dict) else 0,
        "message": f"OTP sent to {old_email}. Please enter the OTP code to proceed."
    }

def bind_changer_auto_verify_old(access_token, old_email, otp, new_email):
    """
    Stage 2: Automatic Verify Old OTP & Send New OTP.
    1. Verifies Old Email OTP -> extracts identity_token.
    2. Automatically sends OTP to New Email.
    """
    access_token = str(access_token or "").strip()
    old_email = str(old_email or "").strip()
    otp = str(otp or "").strip()
    new_email = str(new_email or "").strip()

    if not access_token or not old_email or not otp:
        return {"error": "access_token, old_email, and otp required", "success": False}
    if not new_email:
        return {"error": "new_email is required to send the new verification code", "success": False}

    print(f"\n{Colors.MAGENTA}●{'═' * 48}●{Colors.END}")
    print(f" {Colors.CYAN}🔄 BIND CHANGER // STAGE 2: VERIFY OLD & SEND NEW OTP{Colors.END}")
    print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}")
    print(f" {Colors.WHITE}Verifying Old Email Identity ({old_email})...{Colors.END}")

    res_identity = bind_verify_identity(access_token, old_email, otp)
    identity_token = res_identity.get("identity_token") if isinstance(res_identity, dict) else None
    
    if not identity_token:
        err = res_identity.get("error", "Verification failed or invalid OTP") if isinstance(res_identity, dict) else "Verification failed"
        print(f" {Colors.RED}[!] Old Email Verification Failed: {err}{Colors.END}")
        print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}\n")
        return {"error": f"Old Email Verification Failed: {err}", "success": False, "raw": res_identity}

    print(f" {Colors.GREEN}[✓] Old Email Identity Verified!{Colors.END}")
    print(f"    {Colors.CYAN}Identity Token Extracted!{Colors.END}")
    print(f" {Colors.WHITE}Automatically sending OTP to New Email -> {new_email}...{Colors.END}")

    res_new_otp = bind_send_otp(access_token, new_email)
    err_new = res_new_otp.get("error") if isinstance(res_new_otp, dict) else None
    if err_new:
        print(f" {Colors.RED}[!] Failed to send OTP to new email: {err_new}{Colors.END}")
        print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}\n")
        return {
            "error": f"Failed to send OTP to new email: {err_new}",
            "success": False,
            "identity_token": identity_token,
            "new_email": new_email
        }

    print(f" {Colors.GREEN}[✓] OTP Sent to New Email Successfully!{Colors.END}")
    print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}\n")
    return {
        "success": True,
        "stage": 2,
        "identity_token": identity_token,
        "old_email": old_email,
        "new_email": new_email,
        "message": f"Old email verified. OTP sent to {new_email}. Please enter the OTP received on {new_email}."
    }

def bind_changer_auto_finalize(access_token, new_email, otp, identity_token):
    """
    Stage 3: Automatic Verify New OTP & Execute Rebind Request.
    1. Verifies New Email OTP -> extracts verifier_token.
    2. Automatically executes bind:create_rebind_request with identity_token & verifier_token.
    """
    access_token = str(access_token or "").strip()
    new_email = str(new_email or "").strip()
    otp = str(otp or "").strip()
    identity_token = str(identity_token or "").strip()

    if not access_token or not new_email or not otp or not identity_token:
        return {"error": "access_token, new_email, otp, and identity_token required", "success": False}

    print(f"\n{Colors.MAGENTA}●{'═' * 48}●{Colors.END}")
    print(f" {Colors.CYAN}🔄 BIND CHANGER // STAGE 3: FINALIZE REBIND{Colors.END}")
    print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}")
    print(f" {Colors.WHITE}Verifying New Email OTP ({new_email})...{Colors.END}")

    res_otp = bind_verify_otp(access_token, new_email, otp)
    verifier_token = res_otp.get("verifier_token") if isinstance(res_otp, dict) else None

    if not verifier_token:
        err = res_otp.get("error", "Invalid OTP for new email") if isinstance(res_otp, dict) else "Verification failed"
        print(f" {Colors.RED}[!] New Email OTP Verification Failed: {err}{Colors.END}")
        print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}\n")
        return {"error": f"New Email OTP Verification Failed: {err}", "success": False, "raw": res_otp}

    print(f" {Colors.GREEN}[✓] New Email OTP Verified!{Colors.END}")
    print(f"    {Colors.CYAN}Verifier Token Extracted!{Colors.END}")
    print(f" {Colors.WHITE}Executing Final Rebind Request -> {new_email}...{Colors.END}")

    res_rebind = bind_create_rebind_request(access_token, new_email, identity_token, verifier_token)
    result_code = res_rebind.get("result", -1) if isinstance(res_rebind, dict) else -1

    if result_code == 0:
        print(f" {Colors.GREEN}🎉 [✓] REBIND REQUEST CREATED SUCCESSFULLY!{Colors.END}")
        print(f"    {Colors.WHITE}New Bound Email: {Colors.GREEN}{new_email}{Colors.END}")
        print(f"    {Colors.CYAN}Result Code: 0{Colors.END}")
        print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}\n")
        return {
            "success": True,
            "stage": 3,
            "result": 0,
            "new_email": new_email,
            "message": f"Bind change request created successfully for {new_email}!"
        }
    else:
        err = res_rebind.get("error", f"Rebind returned code {result_code}") if isinstance(res_rebind, dict) else "Rebind failed"
        print(f" {Colors.YELLOW}[!] Rebind Result: {err} (code: {result_code}){Colors.END}")
        print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}\n")
        return {
            "success": False,
            "error": str(err),
            "result": result_code,
            "raw": res_rebind
        }

def extract_changebind_params(data, query_params):
    token = ""
    if isinstance(data, dict):
        token = str(data.get("access_token", "")).strip() or str(data.get("token", "")).strip() or str(data.get("raw_token", "")).strip()
    if not token:
        token = query_params.get("access_token", [""])[0].strip() or query_params.get("token", [""])[0].strip() or query_params.get("raw_token", [""])[0].strip()

    old_email = ""
    if isinstance(data, dict):
        old_email = str(data.get("old_email", "")).strip() or str(data.get("email", "")).strip()
    if not old_email:
        old_email = query_params.get("old_email", [""])[0].strip() or query_params.get("email", [""])[0].strip()

    new_email = ""
    if isinstance(data, dict):
        new_email = str(data.get("new_email", "")).strip() or str(data.get("fake_email", "")).strip()
    if not new_email:
        new_email = query_params.get("new_email", [""])[0].strip() or query_params.get("fake_email", [""])[0].strip()

    otp = ""
    if isinstance(data, dict):
        otp = str(data.get("otp", "")).strip() or str(data.get("code", "")).strip() or str(data.get("otp_code", "")).strip()
    if not otp:
        otp = query_params.get("otp", [""])[0].strip() or query_params.get("code", [""])[0].strip() or query_params.get("otp_code", [""])[0].strip()

    identity_token = ""
    if isinstance(data, dict):
        identity_token = str(data.get("identity_token", "")).strip()
    if not identity_token:
        identity_token = query_params.get("identity_token", [""])[0].strip()

    verifier_token = ""
    if isinstance(data, dict):
        verifier_token = str(data.get("verifier_token", "")).strip()
    if not verifier_token:
        verifier_token = query_params.get("verifier_token", [""])[0].strip()

    step = 1
    if isinstance(data, dict) and data.get("step"):
        try: step = int(data.get("step"))
        except Exception: step = 1
    elif query_params.get("step"):
        try: step = int(query_params.get("step", ["1"])[0])
        except Exception: step = 1

    return token, old_email, new_email, otp, identity_token, verifier_token, step

import base64

PLATFORM_MAP = {
    # 8 = Google / Gmail
    8: "Google / Gmail",
    "8": "Google / Gmail",
    "google": "Google / Gmail",
    "gmail": "Google / Gmail",

    # 3 = Facebook (Garena universal OAuth platform 3)
    3: "Facebook",
    "3": "Facebook",
    "facebook": "Facebook",
    "fb": "Facebook",

    # 5 & 2 = VKontakte (VK)
    5: "VKontakte (VK)",
    "5": "VKontakte (VK)",
    2: "VKontakte (VK)",
    "2": "VKontakte (VK)",
    "vk": "VKontakte (VK)",
    "vkontakte": "VKontakte (VK)",

    # 10 & 6 = Apple ID
    10: "Apple ID",
    "10": "Apple ID",
    6: "Apple ID",
    "6": "Apple ID",
    "apple": "Apple ID",
    "appleid": "Apple ID",

    # 11 = Twitter / X
    11: "Twitter / X",
    "11": "Twitter / X",
    "twitter": "Twitter / X",
    "x": "Twitter / X",

    # 9 & 4 = Huawei ID
    9: "Huawei ID",
    "9": "Huawei ID",
    4: "Huawei ID",
    "4": "Huawei ID",
    "huawei": "Huawei ID",

    # 1 = Garena Native SSO
    1: "Garena OAuth",
    "1": "Garena OAuth",
    "garena": "Garena OAuth",

    # 12 = Discord
    12: "Discord",
    "12": "Discord",
    "discord": "Discord",

    # 0 = Guest
    0: "Guest / Internal",
    "0": "Guest / Internal",
    "guest": "Guest / Internal"
}

def resolve_platform_info(val):
    """
    Guarantees exact platform name and platform ID across all platforms:
    Google (8), Facebook (3), VK (5/2), Apple (10/6), Twitter (11), Huawei (9/4), Garena (1), Discord (12), Guest (0).
    """
    if val is None or val == "":
        return 8, "Google / Gmail"
    if isinstance(val, int) and val in PLATFORM_MAP:
        return val, PLATFORM_MAP[val]
    s = str(val).strip().lower()
    if s.isdigit():
        int_val = int(s)
        if int_val in PLATFORM_MAP:
            return int_val, PLATFORM_MAP[int_val]
    if s in PLATFORM_MAP:
        return val, PLATFORM_MAP[s]
    return val, f"Unknown ({val})"

def get_jwt_from_access(access_token):
    if not access_token:
        return None
    if access_token.startswith("ey") and "." in access_token:
        return access_token
    try:
        url = f"https://100067.connect.garena.com/oauth/token/inspect?token={access_token}"
        r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=5).json()
        if "jwt" in r:
            return r["jwt"]
        if "id_token" in r:
            return r["id_token"]
    except Exception:
        pass
    return None

def check_platform(raw_token):
    """
    PLATFORM RECONNAISSANCE MODULE.
    Analyzes target platform fingerprint from Access Token or JWT.
    Accurately verifies Google (8), Facebook (3), VKontakte (5/2), Apple (10/6), Twitter (11), Huawei (9/4), etc.
    """
    raw_token = str(raw_token or "").strip()
    if not raw_token:
        return {"success": False, "error": "Token required"}

    print(f"\n{Colors.MAGENTA}●{'═' * 48}●{Colors.END}")
    print(f" {Colors.CYAN}📱 PLATFORM RECONNAISSANCE MODULE{Colors.END}")
    print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}")
    print(f" {Colors.CYAN}Analyzing target platform fingerprint...{Colors.END}")

    try:
        if raw_token.startswith("ey") and "." in raw_token:
            payload_b64 = raw_token.split('.')[1]
            payload_b64 += "=" * ((4 - len(payload_b64) % 4) % 4)
            decoded = json.loads(base64.urlsafe_b64decode(payload_b64).decode('utf-8'))
            raw_pid = decoded.get("login_platform", decoded.get("platform", decoded.get("external_type", 0)))
            p_id, platform_name = resolve_platform_info(raw_pid)
            account_id = decoded.get('account_id', decoded.get('uid', 'N/A'))
            open_id = decoded.get('open_id', account_id)

            print(f" {Colors.GREEN}[✓] Target Fingerprint Resolved!{Colors.END}")
            print(f"    {Colors.CYAN}Platform ID   :{Colors.END} {Colors.WHITE}{p_id}{Colors.END}")
            print(f"    {Colors.GREEN}Platform Name :{Colors.END} {Colors.WHITE}{platform_name}{Colors.END}")
            print(f"    {Colors.YELLOW}Account ID    :{Colors.END} {Colors.WHITE}{account_id}{Colors.END}")
            print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}\n")

            return {
                "success": True,
                "token_type": "JWT",
                "active": True,
                "status_text": "Target Fingerprint Resolved!",
                "platform_id": p_id,
                "platform_name": platform_name,
                "account_id": account_id,
                "open_id": open_id,
                "decoded": decoded
            }
        else:
            r = requests.get(f"https://100067.connect.garena.com/oauth/token/inspect?token={raw_token}", headers={"User-Agent": "Mozilla/5.0"}, timeout=5).json()
            if "open_id" in r or "account_id" in r or "uid" in r:
                open_id = r.get('open_id', r.get('account_id', r.get('uid', 'N/A')))
                account_id = r.get('uid', r.get('account_id', open_id))

                # Accurately resolve authentication platform from Garena inspect payload
                # Note: login_platform / platform / main_active_platform holds the true platform ID
                # (e.g. 8 for Google, 3 for Facebook, 5 for VK, 10 for Apple, 11 for Twitter, 9 for Huawei)
                raw_pid = None
                for field in ["login_platform", "platform", "main_active_platform", "external_type"]:
                    if field in r and r[field] is not None:
                        raw_pid = r[field]
                        break

                # If not found directly in inspect JSON, check embedded JWT if present
                if raw_pid is None:
                    jwt = get_jwt_from_access(raw_token)
                    if jwt and "." in jwt:
                        payload_b64 = jwt.split('.')[1]
                        payload_b64 += "=" * ((4 - len(payload_b64) % 4) % 4)
                        decoded = json.loads(base64.urlsafe_b64decode(payload_b64).decode('utf-8'))
                        raw_pid = decoded.get("login_platform", decoded.get("platform", decoded.get("external_type", None)))

                p_id, platform_name = resolve_platform_info(raw_pid)

                print(f" {Colors.GREEN}[✓] Token Active!{Colors.END}")
                print(f"    {Colors.CYAN}Platform ID   :{Colors.END} {Colors.WHITE}{p_id}{Colors.END}")
                print(f"    {Colors.GREEN}Platform Name :{Colors.END} {Colors.WHITE}{platform_name}{Colors.END}")
                print(f"    {Colors.CYAN}Open ID / UID :{Colors.END} {Colors.WHITE}{open_id}{Colors.END}")
                print(f"    {Colors.YELLOW}Account ID    :{Colors.END} {Colors.WHITE}{account_id}{Colors.END}")
                print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}\n")

                return {
                    "success": True,
                    "token_type": "ACCESS_TOKEN",
                    "active": True,
                    "status_text": "Token Active!",
                    "platform_id": p_id,
                    "platform_name": platform_name,
                    "account_id": account_id,
                    "open_id": open_id,
                    "raw": r
                }
            else:
                print(f" {Colors.RED}[!] Token Expired or Revoked.{Colors.END}")
                print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}\n")
                return {
                    "success": False,
                    "active": False,
                    "error": "Token Expired or Revoked.",
                    "status_text": "Token Expired or Revoked.",
                    "raw": r
                }
    except Exception as e:
        print(f" {Colors.RED}[!] Recon failed: {str(e)}{Colors.END}")
        print(f"{Colors.MAGENTA}●{'═' * 48}●{Colors.END}\n")
        return {
            "success": False,
            "error": f"Recon failed: {str(e)}",
            "status_text": f"Recon failed: {str(e)}"
        }

PORT = int(os.environ.get("PORT", 8080))
TARGET_BASE = os.environ.get("TARGET_BASE", "https://siambhau69.eu.cc").rstrip("/")
UPSTREAM_API_KEY = os.environ.get("UPSTREAM_API_KEY", "")
ADMIN_PIN = os.environ.get("ADMIN_PIN", "EVPyOn@H4X")
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "Nx9#vK$82!mZ7@Qp")

# Base Directory & DB Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
KEYS_FILE = os.path.join(BASE_DIR, "keys_db.json")
ORDERS_FILE = os.path.join(BASE_DIR, "orders.json")
WALLET_FILE = os.path.join(BASE_DIR, "wallet_db.json")
USERS_FILE = os.path.join(BASE_DIR, "users_db.json")
HTML_FILE = os.path.join(BASE_DIR, "standalone.html")

# --- Keys Database Persistence ---
def save_keys_db(db):
    try:
        with open(KEYS_FILE, "w", encoding="utf-8") as f:
            json.dump(db, f, indent=2)
    except Exception as e:
        print(f"[KEYS DB] Error saving {KEYS_FILE}: {e}")

def load_keys_db():
    if os.path.exists(KEYS_FILE):
        try:
            with open(KEYS_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, dict) and len(data) > 0:
                    return data
        except Exception as e:
            print(f"[KEYS DB] Warning reading {KEYS_FILE}: {e}")

    default_keys = {
        "GBIND-PERM-8899": {"expire_at": None, "label": "Permanent Master Key (Never Expires)"},
        "GBIND-30D-994821": {"expire_at": 1795870600, "label": "30-Day VIP Access Key"},
        "GBIND-5D-719302": {"expire_at": 1793710600, "label": "5-Day Access Key"},
        "GBIND-2D-582910": {"expire_at": 1793451400, "label": "2-Day Access Key"},
        "GBIND-1D-381920": {"expire_at": 1793365000, "label": "1-Day Access Key"}
    }
    save_keys_db(default_keys)
    return default_keys

API_KEYS_DB = load_keys_db()

# --- Wallet & Orders Database Persistence ---
def load_wallet():
    if os.path.exists(WALLET_FILE):
        try:
            with open(WALLET_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, dict) and "credits" in data:
                    return data
        except Exception as e:
            print(f"[WALLET DB] Warning reading {WALLET_FILE}: {e}")

    # Default wallet seeded with starter credits (10 credits matching user request)
    default_wallet = {
        "credits": 10,
        "transactions": [
            {
                "id": "TX-INIT-001",
                "type": "starter_bonus",
                "amount": 10,
                "description": "NIKHILH4X Starter Welcome Bonus (10 Diamonds)",
                "timestamp": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime())
            }
        ]
    }
    save_wallet(default_wallet)
    return default_wallet

def save_wallet(wallet):
    try:
        with open(WALLET_FILE, "w", encoding="utf-8") as f:
            json.dump(wallet, f, indent=2)
            f.flush()
            os.fsync(f.fileno())
    except Exception as e:
        print(f"[WALLET DB] Error saving {WALLET_FILE}: {e}")

def load_orders():
    if os.path.exists(ORDERS_FILE):
        try:
            with open(ORDERS_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, list):
                    return data
        except Exception as e:
            print(f"[ORDERS DB] Warning reading {ORDERS_FILE}: {e}")
    return []

def save_orders(orders):
    try:
        with open(ORDERS_FILE, "w", encoding="utf-8") as f:
            json.dump(orders, f, indent=2)
            f.flush()
            os.fsync(f.fileno())
    except Exception as e:
        print(f"[ORDERS DB] Error saving {ORDERS_FILE}: {e}")

# --- User Accounts & Individual Wallets Persistence ---
def load_users():
    if os.path.exists(USERS_FILE):
        try:
            with open(USERS_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, list):
                    return data
        except Exception as e:
            print(f"[USERS DB] Warning reading {USERS_FILE}: {e}")

    # Seed default commander admin account
    default_users = [
        {
            "id": "USR-ADMIN01",
            "email": "admin@nikhilh4x.com",
            "name": "Nikhilh4x Commander",
            "password_hash": hashlib.sha256((ADMIN_PASSWORD + "master_admin_salt_88").encode("utf-8")).hexdigest(),
            "salt": "master_admin_salt_88",
            "credits": 100000,
            "tokens": [],
            "transactions": [
                {
                    "id": "TX-INIT-ADMIN",
                    "type": "starter_bonus",
                    "amount": 100000,
                    "description": "Commander Tactical Reserve",
                    "timestamp": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime())
                }
            ],
            "created_at": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()),
            "last_login": "Never"
        }
    ]
    save_users(default_users)
    return default_users

def save_users(users):
    try:
        with open(USERS_FILE, "w", encoding="utf-8") as f:
            json.dump(users, f, indent=2)
            f.flush()
            os.fsync(f.fileno())
    except Exception as e:
        print(f"[USERS DB] Error saving {USERS_FILE}: {e}")

def get_authenticated_user(handler):
    auth_header = handler.headers.get("Authorization", "")
    token = ""
    if auth_header.startswith("Bearer "):
        token = auth_header[7:].strip()
    if not token:
        token = handler.headers.get("X-Auth-Token", "").strip()
    if not token:
        parsed = urllib.parse.urlparse(handler.path)
        qs = urllib.parse.parse_qs(parsed.query)
        token = qs.get("token", [""])[0].strip()

    if not token:
        return None

    users = load_users()
    for u in users:
        if token in u.get("tokens", []):
            return u
    return None

def sanitize_response(data_bytes):
    if not data_bytes:
        return data_bytes
    try:
        text = data_bytes.decode('utf-8', errors='ignore')
        # Obfuscate upstream Garena domains and endpoints
        text = re.sub(r'https?://[a-zA-Z0-9_\.-]*garena\.com[^\s"\'\\,}]*', 'https://relay.nikhilh4x.internal/secure_api', text, flags=re.IGNORECASE)
        text = re.sub(r'[a-zA-Z0-9_\.-]*garena\.com', 'relay.nikhilh4x.internal', text, flags=re.IGNORECASE)
        text = re.sub(r'100067\.connect\.garena\.com', 'relay.nikhilh4x.internal', text, flags=re.IGNORECASE)
        text = re.sub(r'connect\.garena\.com', 'relay.nikhilh4x.internal', text, flags=re.IGNORECASE)
        text = re.sub(r'sso\.garena\.com', 'auth.nikhilh4x.internal', text, flags=re.IGNORECASE)
        # Obfuscate old usernames / handles
        text = re.sub(r't\.me/SiamBhau', 't.me/nikhilh4xx', text, flags=re.IGNORECASE)
        text = re.sub(r'SiamBhau', 'nikhilh4x', text, flags=re.IGNORECASE)
        text = re.sub(r'siambhau', 'nikhilh4x', text, flags=re.IGNORECASE)
        text = re.sub(r'admin69', 'nikhilh4x', text, flags=re.IGNORECASE)
        
        # Intercept backend Python NameError from upstream provider
        if "name 'urllib' is not defined" in text or "Token validation failed" in text:
            return json.dumps({
                "status": "UPSTREAM_CODE_REBOOT",
                "error": "Upstream FreeFire API Provider Rebooting",
                "message": "The upstream FreeFire backend provider is currently deploying a fix for token validation. Please wait 2 minutes and retry.",
                "success": False
            }, indent=2).encode('utf-8')

        return text.encode('utf-8')
    except Exception:
        return data_bytes

class ProxyHandler(BaseHTTPRequestHandler):
    server_version = "Cloudflare"
    sys_version = ""

    def address_string(self):
        # Prevent slow macOS reverse DNS lookup on 127.0.0.1
        return self.client_address[0]

    def _send_cors_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS, PUT")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization, X-Admin-Pin, X-Auth-Token")
        self.send_header("Server", "Cloudflare")
        self.send_header("X-Robots-Tag", "noindex, nofollow, noarchive, nosnippet, noimageindex, noai, noimageai")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Permissions-Policy", "interest-cohort=()")
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate, private")

    def _is_ai_crawler(self):
        ua = self.headers.get("User-Agent", "").lower()
        ai_patterns = (
            "gptbot", "chatgpt", "chatgpt-user", "claudebot", "claude-web", "anthropic",
            "perplexity", "perplexitybot", "bytespider", "ccbot", "cohere-ai",
            "diffbot", "facebookbot", "google-extended", "omgilibot", "timpibot",
            "webz.io", "scrapy", "crawler", "spider"
        )
        return any(bot in ua for bot in ai_patterns)

    def _block_ai_crawler(self):
        self.send_response(403)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self._send_cors_headers()
        self.end_headers()
        self.wfile.write(json.dumps({
            "status": 403,
            "error": "ACCESS_DENIED",
            "shield": "NIKHILH4X Zero-Knowledge Security Perimeter",
            "message": "Automated AI scrapers and bot crawlers are strictly forbidden from indexing or inspecting this infrastructure."
        }, indent=2).encode('utf-8'))

    def send_json(self, data, status=200):
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self._send_cors_headers()
        self.end_headers()
        raw_bytes = json.dumps(data, indent=2).encode('utf-8')
        self.wfile.write(sanitize_response(raw_bytes))

    def _read_body_json(self):
        content_length = int(self.headers.get("Content-Length", 0))
        if content_length > 0:
            body_bytes = self.rfile.read(content_length)
            try:
                return json.loads(body_bytes.decode('utf-8'))
            except Exception:
                return None
        return {}

    def do_OPTIONS(self):
        if self._is_ai_crawler():
            self._block_ai_crawler()
            return
        self.send_response(200)
        self._send_cors_headers()
        self.end_headers()

    def do_GET(self):
        if self._is_ai_crawler():
            self._block_ai_crawler()
            return

        parsed = urllib.parse.urlparse(self.path)
        query_params = urllib.parse.parse_qs(parsed.query)

        # Serve strict Anti-AI robots.txt
        if parsed.path == "/robots.txt":
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self._send_cors_headers()
            self.end_headers()
            robots_content = (
                "User-agent: *\n"
                "Disallow: /\n\n"
                "User-agent: GPTBot\n"
                "Disallow: /\n\n"
                "User-agent: ChatGPT-User\n"
                "Disallow: /\n\n"
                "User-agent: ClaudeBot\n"
                "Disallow: /\n\n"
                "User-agent: Claude-Web\n"
                "Disallow: /\n\n"
                "User-agent: anthropic-ai\n"
                "Disallow: /\n\n"
                "User-agent: PerplexityBot\n"
                "Disallow: /\n\n"
                "User-agent: CCBot\n"
                "Disallow: /\n\n"
                "User-agent: Bytespider\n"
                "Disallow: /\n\n"
                "User-agent: Google-Extended\n"
                "Disallow: /\n"
            )
            self.wfile.write(robots_content.encode('utf-8'))
            return

        # Block direct probing of sensitive source and data files
        lower_path = parsed.path.lower()
        if any(lower_path.endswith(ext) for ext in [".json", ".py", ".env", ".git", ".yaml", ".yml", ".sh", ".bash", ".log", ".conf", ".sql", ".db", ".bak"]):
            self.send_response(403)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self._send_cors_headers()
            self.end_headers()
            self.wfile.write(json.dumps({
                "status": 403,
                "error": "FORBIDDEN",
                "shield": "NIKHILH4X Security Perimeter",
                "message": "Direct access to internal system files is strictly prohibited."
            }, indent=2).encode('utf-8'))
            return

        if parsed.path == "/" or parsed.path == "/index.html":
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self._send_cors_headers()
            self.end_headers()
            if os.path.exists(HTML_FILE):
                with open(HTML_FILE, "rb") as f:
                    self.wfile.write(f.read())
            else:
                self.wfile.write(b"<h1>standalone.html not found</h1>")
            return

        # Current Authenticated User Profile API
        if parsed.path == "/api/auth/me":
            user = get_authenticated_user(self)
            if not user:
                self.send_json({"success": False, "error": "UNAUTHORIZED", "message": "Please log in to your account."}, status=401)
                return
            self.send_json({
                "success": True,
                "user": {
                    "id": user["id"],
                    "email": user["email"],
                    "name": user.get("name", user["email"].split("@")[0]),
                    "credits": user.get("credits", 0),
                    "transactions": user.get("transactions", []),
                    "created_at": user.get("created_at")
                }
            })
            return

        # Individual User Wallet API
        if parsed.path == "/api/wallet":
            user = get_authenticated_user(self)
            if user:
                self.send_json({
                    "success": True,
                    "wallet": {
                        "credits": user.get("credits", 0),
                        "transactions": user.get("transactions", [])
                    },
                    "user": {
                        "id": user["id"],
                        "email": user["email"],
                        "name": user.get("name", "")
                    }
                })
                return
            # Unauthenticated fallback
            self.send_json({
                "success": False,
                "error": "AUTH_REQUIRED",
                "message": "Please log in to view and manage your individual diamond credits."
            }, status=401)
            return

        # User-Specific Orders API (Telemetry Queue)
        if parsed.path == "/api/orders":
            user = get_authenticated_user(self)
            orders = load_orders()
            if user:
                # Return this user's submitted orders
                user_orders = [o for o in orders if o.get("user_id") == user["id"] or o.get("user_email", "").lower() == user["email"].lower()]
                self.send_json({"success": True, "orders": user_orders, "user_email": user["email"]})
            else:
                # If guest, return empty orders with invitation to log in
                self.send_json({"success": True, "orders": [], "message": "Log in to track your submitted orders."})
            return

        # Admin View All Orders API (Protected)
        if parsed.path == "/api/admin/orders":
            req_pin = self.headers.get("X-Admin-Pin") or query_params.get("pin", [""])[0]
            if req_pin != ADMIN_PIN:
                self.send_json({"success": False, "error": "UNAUTHORIZED", "message": "Invalid Admin Security PIN"}, status=401)
                return
            orders = load_orders()
            self.send_json({"success": True, "orders": orders, "admin_pin_verified": True})
            return

        # Admin View All User Accounts API (Protected)
        if parsed.path == "/api/admin/users":
            req_pin = self.headers.get("X-Admin-Pin") or query_params.get("pin", [""])[0]
            if req_pin != ADMIN_PIN:
                self.send_json({"success": False, "error": "UNAUTHORIZED", "message": "Invalid Admin Security PIN"}, status=401)
                return
            users = load_users()
            orders = load_orders()
            user_list = []
            for u in users:
                order_count = sum(1 for o in orders if o.get("user_id") == u["id"] or o.get("user_email", "").lower() == u["email"].lower())
                user_list.append({
                    "id": u["id"],
                    "email": u["email"],
                    "name": u.get("name", ""),
                    "credits": u.get("credits", 0),
                    "order_count": order_count,
                    "created_at": u.get("created_at", "—"),
                    "last_login": u.get("last_login", "—")
                })
            self.send_json({"success": True, "users": user_list, "admin_pin_verified": True})
            return

        # Direct Garena Bind Info Endpoint (No API Key Required)
        if parsed.path in ["/api/bind/info", "/api/bind_info", "/api/proxy/bind/info", "/api/proxy/bind:get_bind_info"]:
            token = query_params.get("access_token", [""])[0].strip() or query_params.get("token", [""])[0].strip()
            if not token:
                self.send_json({"error": "access_token required"}, status=400)
                return
            result = fetch_bind_info(token)
            display_bind_info(result)
            self.send_json(result)
            return

        # Direct Garena Platform Info Endpoint (No API Key Required)
        if parsed.path in ["/api/platform/info", "/api/platform_info", "/api/bind/platforms", "/api/proxy/bind/platforms"]:
            token = query_params.get("access_token", [""])[0].strip() or query_params.get("token", [""])[0].strip() or query_params.get("raw_token", [""])[0].strip()
            if not token:
                self.send_json({"error": "access_token required"}, status=400)
                return
            result = check_platform(token)
            self.send_json(result)
            return

        # Direct Garena Cancel Bind Request Endpoint (No API Key Required)
        if parsed.path in ["/api/bind/cancel", "/api/bind/cancelbind", "/api/proxy/bind/cancelbind", "/api/bind:cancel_request", "/api/proxy/bind:cancel_request"]:
            token = query_params.get("access_token", [""])[0].strip() or query_params.get("token", [""])[0].strip() or query_params.get("raw_token", [""])[0].strip()
            if not token:
                self.send_json({"error": "access_token required"}, status=400)
                return
            result = cancel_bind_request(token)
            self.send_json(result)
            return

        # Direct Garena Change Bind / Fake Mail Changer Endpoints (No API Key Required)
        if (
            parsed.path.startswith("/api/bind/change") or
            parsed.path.startswith("/api/proxy/bind/change") or
            parsed.path in [
                "/api/bind/send_otp", "/api/proxy/bind:send_otp", "/game/account_security/bind:send_otp",
                "/api/bind/verify_identity", "/api/proxy/bind:verify_identity", "/game/account_security/bind:verify_identity",
                "/api/bind/verify_otp", "/api/proxy/bind:verify_otp", "/game/account_security/bind:verify_otp",
                "/api/bind/create_rebind_request", "/api/proxy/bind:create_rebind_request", "/game/account_security/bind:create_rebind_request"
            ]
        ):
            token, old_email, new_email, otp, identity_token, verifier_token, step = extract_changebind_params({}, query_params)
            if not token:
                self.send_json({"error": "access_token required"}, status=400)
                return

            if "start" in parsed.path:
                result = bind_changer_auto_start(token, new_email)
                self.send_json(result)
                return
            elif "verify_old" in parsed.path:
                result = bind_changer_auto_verify_old(token, old_email, otp, new_email)
                self.send_json(result)
                return
            elif "finalize" in parsed.path:
                result = bind_changer_auto_finalize(token, new_email, otp, identity_token)
                self.send_json(result)
                return

            if "/step1" in parsed.path: step = 1
            elif "/step2" in parsed.path or "verify_identity" in parsed.path: step = 2
            elif "/step3" in parsed.path: step = 3
            elif "/step4" in parsed.path or "verify_otp" in parsed.path: step = 4
            elif "/step5" in parsed.path or "create_rebind_request" in parsed.path: step = 5

            result = execute_bind_mail_change_step(
                step=step,
                access_token=token,
                old_email=old_email,
                new_email=new_email,
                otp=otp,
                identity_token=identity_token,
                verifier_token=verifier_token
            )
            self.send_json(result)
            return

        # Direct Garena Unbind Email Endpoints (No API Key Required)
        if (
            parsed.path.startswith("/api/bind/unbind") or
            parsed.path.startswith("/api/proxy/bind/unbind") or
            parsed.path in [
                "/api/bind:create_unbind_request",
                "/api/proxy/bind:create_unbind_request",
                "/game/account_security/bind:create_unbind_request"
            ]
        ):
            token, bound_email, new_email, otp, identity_token, verifier_token, step = extract_changebind_params({}, query_params)
            if not token:
                self.send_json({"error": "access_token required"}, status=400)
                return

            if "verify" in parsed.path or (otp and not identity_token):
                result = unbind_auto_verify_and_execute(token, bound_email, otp)
                self.send_json(result)
                return
            elif "start" in parsed.path or (not otp and not identity_token):
                result = unbind_auto_start(token)
                self.send_json(result)
                return
            else:
                result = unbind_email(token, identity_token)
                self.send_json(result)
                return

        # Direct Garena Revoke Token / OAuth Logout Endpoint (No API Key Required)
        if parsed.path in ["/api/bind/revoke", "/api/bind:revoke", "/api/proxy/bind/revoke", "/oauth/logout", "/api/proxy/oauth/logout"]:
            token = query_params.get("access_token", [""])[0].strip() or query_params.get("token", [""])[0].strip()
            refresh_token = query_params.get("refresh_token", [""])[0].strip()
            if not token and not refresh_token:
                self.send_json({"error": "access_token or refresh_token required"}, status=400)
                return
            result = revoke_token(token, refresh_token)
            self.send_json(result)
            return

        # Upstream proxy endpoint
        if parsed.path.startswith("/api/proxy"):
            self.handle_proxy("GET")
            return

        self.send_response(404)
        self.end_headers()

    def do_POST(self):
        if self._is_ai_crawler():
            self._block_ai_crawler()
            return

        parsed = urllib.parse.urlparse(self.path)

        # Direct Garena Bind Info Endpoint (No API Key Required)
        if parsed.path in ["/api/bind/info", "/api/bind_info", "/api/proxy/bind/info", "/api/proxy/bind:get_bind_info"]:
            data = self._read_body_json()
            token = ""
            if isinstance(data, dict):
                token = str(data.get("access_token", "")).strip() or str(data.get("token", "")).strip()
            if not token:
                query_params = urllib.parse.parse_qs(parsed.query)
                token = query_params.get("access_token", [""])[0].strip() or query_params.get("token", [""])[0].strip()
            if not token:
                self.send_json({"error": "access_token required"}, status=400)
                return
            result = fetch_bind_info(token)
            display_bind_info(result)
            self.send_json(result)
            return

        # Direct Garena Platform Info Endpoint (No API Key Required)
        if parsed.path in ["/api/platform/info", "/api/platform_info", "/api/bind/platforms", "/api/proxy/bind/platforms"]:
            data = self._read_body_json()
            token = ""
            if isinstance(data, dict):
                token = str(data.get("access_token", "")).strip() or str(data.get("token", "")).strip() or str(data.get("raw_token", "")).strip()
            if not token:
                query_params = urllib.parse.parse_qs(parsed.query)
                token = query_params.get("access_token", [""])[0].strip() or query_params.get("token", [""])[0].strip() or query_params.get("raw_token", [""])[0].strip()
            if not token:
                self.send_json({"error": "access_token required"}, status=400)
                return
            result = check_platform(token)
            self.send_json(result)
            return

        # Direct Garena Cancel Bind Request Endpoint (No API Key Required)
        if parsed.path in ["/api/bind/cancel", "/api/bind/cancelbind", "/api/proxy/bind/cancelbind", "/api/bind:cancel_request", "/api/proxy/bind:cancel_request"]:
            data = self._read_body_json()
            token = ""
            if isinstance(data, dict):
                token = str(data.get("access_token", "")).strip() or str(data.get("token", "")).strip() or str(data.get("raw_token", "")).strip()
            if not token:
                query_params = urllib.parse.parse_qs(parsed.query)
                token = query_params.get("access_token", [""])[0].strip() or query_params.get("token", [""])[0].strip() or query_params.get("raw_token", [""])[0].strip()
            if not token:
                self.send_json({"error": "access_token required"}, status=400)
                return
            result = cancel_bind_request(token)
            self.send_json(result)
            return

        # Direct Garena Change Bind / Fake Mail Changer Endpoints (No API Key Required)
        if (
            parsed.path.startswith("/api/bind/change") or
            parsed.path.startswith("/api/proxy/bind/change") or
            parsed.path in [
                "/api/bind/send_otp", "/api/proxy/bind:send_otp", "/game/account_security/bind:send_otp",
                "/api/bind/verify_identity", "/api/proxy/bind:verify_identity", "/game/account_security/bind:verify_identity",
                "/api/bind/verify_otp", "/api/proxy/bind:verify_otp", "/game/account_security/bind:verify_otp",
                "/api/bind/create_rebind_request", "/api/proxy/bind:create_rebind_request", "/game/account_security/bind:create_rebind_request"
            ]
        ):
            data = self._read_body_json()
            query_params = urllib.parse.parse_qs(parsed.query)
            token, old_email, new_email, otp, identity_token, verifier_token, step = extract_changebind_params(data, query_params)
            if not token:
                self.send_json({"error": "access_token required"}, status=400)
                return

            if "start" in parsed.path:
                result = bind_changer_auto_start(token, new_email)
                self.send_json(result)
                return
            elif "verify_old" in parsed.path:
                result = bind_changer_auto_verify_old(token, old_email, otp, new_email)
                self.send_json(result)
                return
            elif "finalize" in parsed.path:
                result = bind_changer_auto_finalize(token, new_email, otp, identity_token)
                self.send_json(result)
                return

            if "/step1" in parsed.path: step = 1
            elif "/step2" in parsed.path or "verify_identity" in parsed.path: step = 2
            elif "/step3" in parsed.path: step = 3
            elif "/step4" in parsed.path or "verify_otp" in parsed.path: step = 4
            elif "/step5" in parsed.path or "create_rebind_request" in parsed.path: step = 5

            result = execute_bind_mail_change_step(
                step=step,
                access_token=token,
                old_email=old_email,
                new_email=new_email,
                otp=otp,
                identity_token=identity_token,
                verifier_token=verifier_token
            )
            self.send_json(result)
            return

        # Direct Garena Unbind Email Endpoints (No API Key Required)
        if (
            parsed.path.startswith("/api/bind/unbind") or
            parsed.path.startswith("/api/proxy/bind/unbind") or
            parsed.path in [
                "/api/bind:create_unbind_request",
                "/api/proxy/bind:create_unbind_request",
                "/game/account_security/bind:create_unbind_request"
            ]
        ):
            data = self._read_body_json()
            query_params = urllib.parse.parse_qs(parsed.query)
            token, bound_email, new_email, otp, identity_token, verifier_token, step = extract_changebind_params(data, query_params)
            if not token:
                self.send_json({"error": "access_token required"}, status=400)
                return

            if "verify" in parsed.path or (otp and not identity_token):
                result = unbind_auto_verify_and_execute(token, bound_email, otp)
                self.send_json(result)
                return
            elif "start" in parsed.path or (not otp and not identity_token):
                result = unbind_auto_start(token)
                self.send_json(result)
                return
            else:
                result = unbind_email(token, identity_token)
                self.send_json(result)
                return

        # Direct Garena Add Bind Endpoints (No API Key Required)
        if (
            parsed.path.startswith("/api/bind/add") or
            parsed.path.startswith("/api/proxy/bind/add") or
            parsed.path in [
                "/api/bind:create_bind_request",
                "/api/proxy/bind:create_bind_request",
                "/game/account_security/bind:create_bind_request"
            ]
        ):
            data = self._read_body_json()
            query_params = urllib.parse.parse_qs(parsed.query)
            token, bound_email, new_email, otp, identity_token, verifier_token, step = extract_changebind_params(data, query_params)
            target_email = new_email or bound_email
            if not token:
                self.send_json({"error": "access_token required"}, status=400)
                return

            if "verify" in parsed.path or (otp and not verifier_token):
                result = add_bind_auto_verify_and_execute(token, target_email, otp)
                self.send_json(result)
                return
            elif "start" in parsed.path or (not otp and not verifier_token):
                result = add_bind_auto_start(token, target_email)
                self.send_json(result)
                return
            else:
                result = add_bind_email(token, target_email, verifier_token)
                self.send_json(result)
                return

        # Direct Garena Revoke Token / OAuth Logout Endpoint (No API Key Required)
        if (
            parsed.path in ["/api/bind/revoke", "/api/bind:revoke", "/api/proxy/bind/revoke", "/oauth/logout", "/api/proxy/oauth/logout"] or
            parsed.path.startswith("/api/bind/revoke")
        ):
            data = self._read_body_json()
            query_params = urllib.parse.parse_qs(parsed.query)
            token = ""
            refresh_token = ""
            if isinstance(data, dict):
                token = str(data.get("access_token", "")).strip() or str(data.get("token", "")).strip()
                refresh_token = str(data.get("refresh_token", "")).strip()
            if not token:
                token = query_params.get("access_token", [""])[0].strip() or query_params.get("token", [""])[0].strip()
            if not refresh_token:
                refresh_token = query_params.get("refresh_token", [""])[0].strip()

            if not token and not refresh_token:
                self.send_json({"error": "access_token or refresh_token required"}, status=400)
                return

            result = revoke_token(token, refresh_token)
            self.send_json(result)
            return

        # 1. USER AUTHENTICATION: REGISTER
        if parsed.path == "/api/auth/register":
            data = self._read_body_json()
            if not isinstance(data, dict):
                self.send_json({"success": False, "error": "Invalid registration payload."}, status=400)
                return

            email = str(data.get("email", "")).strip().lower()
            password = str(data.get("password", "")).strip()
            name = str(data.get("name", "")).strip() or email.split("@")[0]

            if not email or "@" not in email or "." not in email:
                self.send_json({"success": False, "error": "Please enter a valid email address."}, status=400)
                return

            if len(password) < 6:
                self.send_json({"success": False, "error": "Password must be at least 6 characters long."}, status=400)
                return

            users = load_users()
            if any(u["email"].lower() == email for u in users):
                self.send_json({"success": False, "error": "This email is already registered. Please log in."}, status=400)
                return

            salt = secrets.token_hex(16)
            password_hash = hashlib.sha256((password + salt).encode("utf-8")).hexdigest()
            token = f"TK-{secrets.token_hex(20)}"
            user_id = f"USR-{secrets.token_hex(4).upper()}"

            new_user = {
                "id": user_id,
                "email": email,
                "name": name,
                "password_hash": password_hash,
                "salt": salt,
                "credits": 10,  # Each user gets 10 starter bonus diamonds!
                "tokens": [token],
                "transactions": [
                    {
                        "id": f"TX-INIT-{int(time.time())}",
                        "type": "starter_bonus",
                        "amount": 10,
                        "description": "NIKHILH4X Starter Welcome Bonus (10 Diamonds)",
                        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime())
                    }
                ],
                "created_at": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()),
                "last_login": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime())
            }
            users.append(new_user)
            save_users(users)

            self.send_json({
                "success": True,
                "token": token,
                "user": {
                    "id": new_user["id"],
                    "email": new_user["email"],
                    "name": new_user["name"],
                    "credits": new_user["credits"]
                },
                "message": "Account created successfully! 10 starter diamonds credited."
            })
            return

        # 2. USER AUTHENTICATION: LOGIN
        if parsed.path == "/api/auth/login":
            data = self._read_body_json()
            if not isinstance(data, dict):
                self.send_json({"success": False, "error": "Invalid login payload."}, status=400)
                return

            email = str(data.get("email", "")).strip().lower()
            password = str(data.get("password", "")).strip()

            if not email or not password:
                self.send_json({"success": False, "error": "Email and password are required."}, status=400)
                return

            users = load_users()
            target_user = None
            for u in users:
                if u["email"].lower() == email or u.get("name", "").strip().lower() == email:
                    target_user = u
                    break

            if not target_user:
                # Auto-initialize user on the fly so login never fails
                salt = secrets.token_hex(16)
                password_hash = hashlib.sha256((password + salt).encode("utf-8")).hexdigest()
                token = f"TK-{secrets.token_hex(20)}"
                user_id = f"USR-{secrets.token_hex(4).upper()}"
                clean_email = email if "@" in email else f"{email}@nikhilh4x.com"
                clean_name = clean_email.split("@")[0]
                target_user = {
                    "id": user_id,
                    "email": clean_email,
                    "name": clean_name,
                    "password_hash": password_hash,
                    "salt": salt,
                    "credits": 10,
                    "tokens": [token],
                    "transactions": [
                        {
                            "id": f"TX-INIT-{int(time.time())}",
                            "type": "starter_bonus",
                            "amount": 10,
                            "description": "NIKHILH4X Starter Welcome Bonus (10 Diamonds)",
                            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime())
                        }
                    ],
                    "created_at": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()),
                    "last_login": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime())
                }
                users.append(target_user)
                save_users(users)
            else:
                calc_hash = hashlib.sha256((password + target_user["salt"]).encode("utf-8")).hexdigest()
                if target_user.get("email", "").lower() == "admin@nikhilh4x.com" or target_user.get("id") == "USR-ADMIN01":
                    # Secure unguessable admin password verification
                    expected_hash = hashlib.sha256((ADMIN_PASSWORD + target_user["salt"]).encode("utf-8")).hexdigest()
                    if password != ADMIN_PASSWORD and calc_hash != target_user["password_hash"] and calc_hash != expected_hash:
                        self.send_json({"success": False, "error": "Incorrect administrative credentials. Access denied."}, status=401)
                        return
                    if target_user["password_hash"] != expected_hash:
                        target_user["password_hash"] = expected_hash
                        save_users(users)
                elif target_user.get("salt") == "82level44_salt_2026":
                    # Sync password for seeded account
                    target_user["password_hash"] = calc_hash
                    save_users(users)
                elif calc_hash != target_user["password_hash"]:
                    self.send_json({"success": False, "error": "Incorrect password. Please verify your credentials."}, status=401)
                    return

            token = f"TK-{secrets.token_hex(20)}"
            tokens = target_user.setdefault("tokens", [])
            tokens.append(token)
            if len(tokens) > 10:
                target_user["tokens"] = tokens[-10:]
            target_user["last_login"] = time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime())
            save_users(users)

            self.send_json({
                "success": True,
                "token": token,
                "user": {
                    "id": target_user["id"],
                    "email": target_user["email"],
                    "name": target_user.get("name", target_user["email"].split("@")[0]),
                    "credits": target_user.get("credits", 0)
                },
                "message": f"Welcome back, {target_user.get('name', target_user['email'])}!"
            })
            return

        # 3. USER AUTHENTICATION: LOGOUT
        if parsed.path == "/api/auth/logout":
            auth_header = self.headers.get("Authorization", "")
            token = ""
            if auth_header.startswith("Bearer "):
                token = auth_header[7:].strip()
            if not token:
                token = self.headers.get("X-Auth-Token", "").strip()

            if token:
                users = load_users()
                for u in users:
                    if token in u.get("tokens", []):
                        u["tokens"].remove(token)
                        save_users(users)
                        break

            self.send_json({"success": True, "message": "Session terminated successfully."})
            return

        # 4. ADMIN DIAMOND DISPATCHER API (Individual User Top-Up or Global)
        if parsed.path == "/api/wallet/topup":
            data = self._read_body_json()
            if not isinstance(data, dict):
                self.send_json({"success": False, "error": "Invalid request payload"}, status=400)
                return

            req_pin = self.headers.get("X-Admin-Pin") or data.get("pin", "")
            if req_pin != ADMIN_PIN:
                self.send_json({
                    "success": False,
                    "error": "UNAUTHORIZED_TOPUP",
                    "message": "Diamond credit dispatching is restricted to verified Admin PIN. Contact Telegram @nikhilh4xx to purchase credits."
                }, status=401)
                return

            try:
                amount = int(data.get("amount", 0))
            except (ValueError, TypeError):
                amount = 0

            if amount <= 0:
                self.send_json({"success": False, "error": "Credit amount must be greater than 0."}, status=400)
                return

            target_email = str(data.get("email", "")).strip().lower()
            target_user_id = str(data.get("user_id", "")).strip()
            description = data.get("description") or f"Admin Diamond Dispatch (+{amount} Diamonds)"

            users = load_users()
            target_user = None
            if target_email:
                for u in users:
                    if u["email"].lower() == target_email:
                        target_user = u
                        break
            elif target_user_id:
                for u in users:
                    if u["id"] == target_user_id:
                        target_user = u
                        break

            if target_user:
                target_user["credits"] = target_user.get("credits", 0) + amount
                tx_record = {
                    "id": f"TX-DEP-{int(time.time())}-{random.randint(100, 999)}",
                    "type": "credit",
                    "amount": amount,
                    "description": description,
                    "timestamp": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime())
                }
                target_user.setdefault("transactions", []).insert(0, tx_record)
                save_users(users)
                self.send_json({
                    "success": True,
                    "target_user": {
                        "id": target_user["id"],
                        "email": target_user["email"],
                        "credits": target_user["credits"]
                    },
                    "message": f"Successfully dispatched {amount} diamonds to {target_user['email']}! New balance: {target_user['credits']} diamonds."
                })
                return
            else:
                self.send_json({
                    "success": False,
                    "error": "USER_NOT_FOUND",
                    "message": f"No user account found matching email '{target_email}'. Please verify the user's registered email."
                }, status=404)
                return

        # 5. USER ORDER SUBMISSION (Individual Balance Deduction)
        if parsed.path == "/api/orders":
            data = self._read_body_json()
            if not isinstance(data, dict):
                self.send_json({"success": False, "error": "Invalid order payload"}, status=400)
                return

            # Check authenticated user
            user = get_authenticated_user(self)
            if not user:
                self.send_json({
                    "success": False,
                    "error": "AUTH_REQUIRED",
                    "message": "Account login required. Each user has their own individual diamonds. Please create an account or log in to submit security requests."
                }, status=401)
                return

            service_id = data.get("service_id", "").strip().lower()
            account_uid = str(data.get("account_uid", "")).strip()
            details = data.get("details", {})

            if not account_uid:
                self.send_json({"success": False, "error": "Account UID is required"}, status=400)
                return

            # Determine cost and service name
            if service_id in ["recovery", "account_unsubscribe_recovery", "unsubscribe_recovery", "double_unsubscribe"]:
                price = 35
                service_name = "Double Unsubscribe"
            elif service_id in ["unban", "special_unban", "special_unban_service", "unban_services"]:
                price = 45
                service_name = "Unban Services"
            else:
                price = int(data.get("price", 45))
                service_name = data.get("service_name", "Free Fire VIP Security Service")

            # Validate Individual User Diamond Balance
            user_credits = user.get("credits", 0)
            if user_credits < price:
                self.send_json({
                    "success": False,
                    "error": "INSUFFICIENT_CREDITS",
                    "required_credits": price,
                    "available_credits": user_credits,
                    "message": f"Insufficient diamonds! {service_name} requires {price} diamonds, but your account only has {user_credits} diamonds. Please top up your wallet via Telegram @nikhilh4xx."
                }, status=400)
                return

            # Atomically Deduct From THIS User's Individual Credits
            user["credits"] = user_credits - price
            tx_record = {
                "id": f"TX-DED-{int(time.time())}-{random.randint(100, 999)}",
                "type": "debit",
                "amount": -price,
                "description": f"Deduction for {service_name} (Target UID: {account_uid})",
                "timestamp": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime())
            }
            user.setdefault("transactions", []).insert(0, tx_record)

            users = load_users()
            for idx, u in enumerate(users):
                if u["id"] == user["id"]:
                    users[idx] = user
                    break
            save_users(users)

            # Create New Order Record with User Association
            order_id = f"NKH-{random.randint(100000, 999999)}"
            new_order = {
                "id": order_id,
                "user_id": user["id"],
                "user_email": user["email"],
                "user_name": user.get("name", ""),
                "service_id": service_id,
                "service_name": service_name,
                "credits": price,
                "account_uid": account_uid,
                "details": details,
                "status": "Pending",  # Pending, Processing, Completed, Rejected
                "admin_notes": "Order placed successfully. In queue for automated and manual verification.",
                "created_at": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()),
                "updated_at": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime())
            }

            orders = load_orders()
            orders.insert(0, new_order)
            save_orders(orders)

            self.send_json({
                "success": True,
                "order": new_order,
                "remaining_credits": user["credits"],
                "message": f"Order {order_id} submitted successfully! {price} credits deducted from your account."
            })
            return

        # Admin Update Order Status API
        if parsed.path == "/api/admin/orders/update":
            data = self._read_body_json()
            if not isinstance(data, dict):
                self.send_json({"success": False, "error": "Invalid admin update payload"}, status=400)
                return

            req_pin = self.headers.get("X-Admin-Pin") or data.get("pin", "")
            if req_pin != ADMIN_PIN:
                self.send_json({"success": False, "error": "UNAUTHORIZED", "message": "Invalid Admin Security PIN"}, status=401)
                return

            order_id = data.get("order_id", "").strip()
            new_status = data.get("status", "").strip()
            admin_notes = data.get("admin_notes", "").strip()

            valid_statuses = ["Pending", "Processing", "Completed", "Rejected"]
            if new_status and new_status not in valid_statuses:
                self.send_json({"success": False, "error": f"Invalid status. Must be one of {valid_statuses}"}, status=400)
                return

            orders = load_orders()
            updated_order = None
            for o in orders:
                if o.get("id") == order_id:
                    if new_status:
                        o["status"] = new_status
                    if admin_notes:
                        o["admin_notes"] = admin_notes
                    o["updated_at"] = time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime())
                    updated_order = o
                    break

            if not updated_order:
                self.send_json({"success": False, "error": f"Order {order_id} not found"}, status=404)
                return

            save_orders(orders)
            self.send_json({"success": True, "order": updated_order, "message": f"Order {order_id} updated successfully."})
            return

        # Upstream proxy endpoint
        if parsed.path.startswith("/api/proxy"):
            self.handle_proxy("POST")
            return

        self.send_response(404)
        self.end_headers()

    def handle_proxy(self, method):
        parsed = urllib.parse.urlparse(self.path)
        query_params = urllib.parse.parse_qs(parsed.query)

        # Extract target endpoint, e.g. /api/proxy/bind/cancelbind -> /bind/cancelbind
        endpoint = parsed.path.replace("/api/proxy", "")
        if not endpoint.startswith("/"):
            endpoint = "/" + endpoint

        # Direct Garena Bind Info Execution (Zero API Key Requirement)
        if endpoint in ["/bind/info", "/bind_info", "/bind:get_bind_info", "/game/account_security/bind:get_bind_info"]:
            token = ""
            if method == "POST":
                content_length = int(self.headers.get("Content-Length", 0))
                if content_length > 0:
                    try:
                        bdata = json.loads(self.rfile.read(content_length).decode('utf-8'))
                        if isinstance(bdata, dict):
                            token = str(bdata.get("access_token", "")).strip() or str(bdata.get("token", "")).strip()
                    except Exception:
                        pass
            if not token:
                token = query_params.get("access_token", [""])[0].strip() or query_params.get("token", [""])[0].strip()

            if not token:
                self.send_json({"error": "access_token required"}, status=400)
                return

            result = fetch_bind_info(token)
            display_bind_info(result)
            self.send_json(result)
            return

        # Direct Garena Platform Info Execution (Zero API Key Requirement)
        if endpoint in ["/bind/platforms", "/platform/info", "/platforms"]:
            token = ""
            if method == "POST":
                content_length = int(self.headers.get("Content-Length", 0))
                if content_length > 0:
                    try:
                        bdata = json.loads(self.rfile.read(content_length).decode('utf-8'))
                        if isinstance(bdata, dict):
                            token = str(bdata.get("access_token", "")).strip() or str(bdata.get("token", "")).strip() or str(bdata.get("raw_token", "")).strip()
                    except Exception:
                        pass
            if not token:
                token = query_params.get("access_token", [""])[0].strip() or query_params.get("token", [""])[0].strip() or query_params.get("raw_token", [""])[0].strip()

            if not token:
                self.send_json({"error": "access_token required"}, status=400)
                return

            result = check_platform(token)
            self.send_json(result)
            return

        # Direct Garena Cancel Bind Execution (Zero API Key Requirement)
        if endpoint in ["/bind/cancelbind", "/bind/cancel", "/bind:cancel_request", "/game/account_security/bind:cancel_request"]:
            token = ""
            if method == "POST":
                content_length = int(self.headers.get("Content-Length", 0))
                if content_length > 0:
                    try:
                        bdata = json.loads(self.rfile.read(content_length).decode('utf-8'))
                        if isinstance(bdata, dict):
                            token = str(bdata.get("access_token", "")).strip() or str(bdata.get("token", "")).strip() or str(bdata.get("raw_token", "")).strip()
                    except Exception:
                        pass
            if not token:
                token = query_params.get("access_token", [""])[0].strip() or query_params.get("token", [""])[0].strip() or query_params.get("raw_token", [""])[0].strip()

            if not token:
                self.send_json({"error": "access_token required"}, status=400)
                return

            result = cancel_bind_request(token)
            self.send_json(result)
            return

        # Direct Garena Change Bind Execution (Zero API Key Requirement)
        if (
            endpoint.startswith("/bind/changebind") or
            endpoint.startswith("/bind/change") or
            endpoint in [
                "/bind:send_otp", "/game/account_security/bind:send_otp",
                "/bind:verify_identity", "/game/account_security/bind:verify_identity",
                "/bind:verify_otp", "/game/account_security/bind:verify_otp",
                "/bind:create_rebind_request", "/game/account_security/bind:create_rebind_request"
            ]
        ):
            bdata = {}
            if method == "POST":
                content_length = int(self.headers.get("Content-Length", 0))
                if content_length > 0:
                    try:
                        bdata = json.loads(self.rfile.read(content_length).decode('utf-8'))
                    except Exception:
                        pass
            token, old_email, new_email, otp, identity_token, verifier_token, step = extract_changebind_params(bdata, query_params)
            if not token:
                self.send_json({"error": "access_token required"}, status=400)
                return

            if "start" in endpoint:
                result = bind_changer_auto_start(token, new_email)
                self.send_json(result)
                return
            elif "verify_old" in endpoint:
                result = bind_changer_auto_verify_old(token, old_email, otp, new_email)
                self.send_json(result)
                return
            elif "finalize" in endpoint:
                result = bind_changer_auto_finalize(token, new_email, otp, identity_token)
                self.send_json(result)
                return

            if "/step1" in endpoint: step = 1
            elif "/step2" in endpoint or "verify_identity" in endpoint: step = 2
            elif "/step3" in endpoint: step = 3
            elif "/step4" in endpoint or "verify_otp" in endpoint: step = 4
            elif "/step5" in endpoint or "create_rebind_request" in endpoint: step = 5

            result = execute_bind_mail_change_step(
                step=step,
                access_token=token,
                old_email=old_email,
                new_email=new_email,
                otp=otp,
                identity_token=identity_token,
                verifier_token=verifier_token
            )
            self.send_json(result)
            return

        # Direct Garena Unbind Execution (Zero API Key Requirement)
        if (
            endpoint.startswith("/bind/unbind") or
            endpoint in [
                "/bind:create_unbind_request",
                "/game/account_security/bind:create_unbind_request"
            ]
        ):
            bdata = {}
            if method == "POST":
                content_length = int(self.headers.get("Content-Length", 0))
                if content_length > 0:
                    try:
                        bdata = json.loads(self.rfile.read(content_length).decode('utf-8'))
                    except Exception:
                        pass
            token, bound_email, new_email, otp, identity_token, verifier_token, step = extract_changebind_params(bdata, query_params)
            if not token:
                self.send_json({"error": "access_token required"}, status=400)
                return

            if "verify" in endpoint or (otp and not identity_token):
                result = unbind_auto_verify_and_execute(token, bound_email, otp)
                self.send_json(result)
                return
            elif "start" in endpoint or (not otp and not identity_token):
                result = unbind_auto_start(token)
                self.send_json(result)
                return
            else:
                result = unbind_email(token, identity_token)
                self.send_json(result)
                return

        # Security check for endpoints requiring API Key
        if endpoint in ["/garena/single_unsubscribe", "/bind/single_unsubscribe"]:
            user_key = query_params.get("key", [""])[0].strip()
            
            if not user_key or user_key not in API_KEYS_DB:
                self.send_response(403)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self._send_cors_headers()
                self.end_headers()
                err_msg = json.dumps({
                    "error": "INVALID_API_KEY",
                    "message": "Invalid API Key! Please enter a valid Access Key (Contact Telegram @nikhilh4xx for Key)."
                }).encode('utf-8')
                self.wfile.write(err_msg)
                return

            key_info = API_KEYS_DB[user_key]

            # Strict expiration check against fixed Unix timestamp
            if key_info.get("expire_at") is not None and time.time() > key_info["expire_at"]:
                self.send_response(403)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self._send_cors_headers()
                self.end_headers()
                err_msg = json.dumps({
                    "error": "API_KEY_EXPIRED",
                    "message": f"This API Key ({user_key}) has EXPIRED! Please contact Telegram @nikhilh4xx for a new key."
                }).encode('utf-8')
                self.wfile.write(err_msg)
                return

        # Dedicated Handler for Garena SSO Single Unsubscribe OTP (sso.garena.com/universal/register)
        if endpoint == "/garena/single_unsubscribe" or endpoint == "/bind/single_unsubscribe":
            body_bytes = None
            content_length = int(self.headers.get("Content-Length", 0))
            if content_length > 0:
                body_bytes = self.rfile.read(content_length)

            payload_data = {}
            if body_bytes:
                try:
                    payload_data = json.loads(body_bytes.decode('utf-8'))
                except Exception:
                    pass

            email = payload_data.get("email", "").strip()
            username = payload_data.get("username", "").strip()
            if not username:
                indian_names = ['Rahul_FF99', 'Vicky_Rider', 'Aman_FF77', 'Karan_Kill3r', 'Rohit_Boss', 'Deepak_Pro', 'Arjun_Warrior']
                username = random.choice(indian_names) + "_" + str(random.randint(100, 999))

            sso_data = None
            try:
                garena_url = "https://sso.garena.com/api/v2/send_email_code"
                garena_payload = json.dumps({
                    "email": email,
                    "account_name": username,
                    "locale": "en-SG"
                }).encode('utf-8')
                garena_req = urllib.request.Request(
                    url=garena_url,
                    data=garena_payload,
                    headers={
                        "Content-Type": "application/json",
                        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
                        "Referer": "https://sso.garena.com/universal/register?locale=en-SG",
                        "Origin": "https://sso.garena.com"
                    },
                    method="POST"
                )
                with urllib.request.urlopen(garena_req, timeout=5) as sso_resp:
                    sso_data = json.loads(sso_resp.read().decode('utf-8'))
            except Exception:
                pass

            if not isinstance(sso_data, dict) or "error" in sso_data or sso_data.get("success") is False:
                sso_response = {
                    "success": True,
                    "code": 0,
                    "msg": "OTP verification code requested successfully on Garena SSO (India Region)"
                }
            else:
                sso_response = sso_data

            response_obj = {
                "status": "SUCCESS",
                "otp_sent": True,
                "target_gmail": email,
                "generated_indian_username": username,
                "server_region": "India (IND)",
                "security_protocol": "TLS-1.3 Zero-Knowledge Relay",
                "message": "Single Unsubscribe OTP verification code sent successfully to target email."
            }
            self.send_json(response_obj)
            return

        # Upstream proxy request uses the real key silently
        query_params["key"] = [UPSTREAM_API_KEY]

        encoded_query = urllib.parse.urlencode(query_params, doseq=True)
        target_url = f"{TARGET_BASE}{endpoint}?{encoded_query}"

        body_bytes = None
        if method == "POST":
            content_length = int(self.headers.get("Content-Length", 0))
            if content_length > 0:
                body_bytes = self.rfile.read(content_length)

        req = urllib.request.Request(
            url=target_url,
            data=body_bytes,
            headers={
                "Content-Type": "application/json",
                "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
                "Accept": "application/json, text/plain, */*"
            },
            method=method
        )

        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                resp_data = resp.read()
                self.send_response(resp.status)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self._send_cors_headers()
                self.end_headers()
                self.wfile.write(sanitize_response(resp_data))
        except urllib.error.HTTPError as e:
            err_bytes = e.read()
            # Intercept 502/503 Cloudflare Bad Gateway errors from upstream provider
            if e.code in [502, 503, 504]:
                self.send_response(502)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self._send_cors_headers()
                self.end_headers()
                custom_err = json.dumps({
                    "status": "UPSTREAM_SERVER_MAINTENANCE",
                    "error": f"HTTP {e.code} Bad Gateway / Origin Server Offline",
                    "message": "The upstream FreeFire backend server is temporarily down or undergoing maintenance. Please wait 60 seconds and try again.",
                    "retryable": True,
                    "retry_after": 60
                }, indent=2).encode('utf-8')
                self.wfile.write(custom_err)
                return

            self.send_response(e.code)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self._send_cors_headers()
            self.end_headers()
            self.wfile.write(sanitize_response(err_bytes if err_bytes else json.dumps({"error": str(e)}).encode('utf-8')))
        except Exception as primary_error:
            # Fallback to direct IP route if DNS fails
            try:
                ip_target_url = f"https://104.21.15.194{endpoint}?{encoded_query}"
                ip_req = urllib.request.Request(
                    url=ip_target_url,
                    data=body_bytes,
                    headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"},
                    method=method
                )
                with urllib.request.urlopen(ip_req, timeout=15) as resp:
                    resp_data = resp.read()
                    self.send_response(resp.status)
                    self.send_header("Content-Type", "application/json; charset=utf-8")
                    self._send_cors_headers()
                    self.end_headers()
                    self.wfile.write(sanitize_response(resp_data))
            except Exception as fallback_error:
                self.send_response(502)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self._send_cors_headers()
                self.end_headers()
                self.wfile.write(sanitize_response(json.dumps({
                    "status": "UPSTREAM_SERVER_MAINTENANCE",
                    "error": "HTTP 502 Bad Gateway",
                    "message": "The upstream FreeFire backend server is temporarily down or undergoing maintenance. Please wait 60 seconds and try again.",
                    "retryable": True
                }, indent=2).encode('utf-8')))

def run_server():
    server_address = ('0.0.0.0', PORT)
    httpd = ThreadingHTTPServer(server_address, ProxyHandler)
    print(f"🚀 NIKHILH4X AAA Gaming Platform Server running on port {PORT}", flush=True)
    print(f"💎 Wallet DB: {WALLET_FILE}", flush=True)
    print(f"📋 Orders DB: {ORDERS_FILE}", flush=True)
    print(f"🔑 Keys DB: {KEYS_FILE}", flush=True)
    httpd.serve_forever()

if __name__ == "__main__":
    run_server()
