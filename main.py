import requests
from urllib.parse import urlencode
import re
import time
import random
import string
import os
import uuid
import binascii
import SignerPy
import secrets
import threading
from concurrent.futures import ThreadPoolExecutor
from ms4 import InfoTik

# Colors for output
RED = '\033[1;31m'
YELLOW = '\033[1;33m'
GREEN = '\033[2;32m'
CYAN = '\033[2;36m'
LIGHT_BLUE = '\033[1;34m'
RESET = '\033[0m'

# ===== إعدادات عامة =====
# رؤوس طلبات temp-mail
TM_HEADERS = {
    "Application-Name": "web",
    "Application-Version": "4.0.0",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Accept": "*/*",
    "Origin": "https://temp-mail.io",
    "Referer": "https://temp-mail.io/",
    "X-Cors-Header": "iaWg3pchvFx48fY",
    "Content-Type": "application/json"
}
TM_CREATE_URL = "https://api.internal.temp-mail.io/api/v3/email/new"
TM_MESSAGES_URL = "https://api.internal.temp-mail.io/api/v3/email/{email}/messages"

# Global variables for target user
target_username = ""
target_user_id = ""
target_sec_uid = ""
lock = threading.Lock()

# بيانات جهاز عشوائية (لـ TikTok)
def make_tiktok_params():
    dd = str(random.randint(1, 10**19))
    return {
    "passport-sdk-version": "6031990",
    "device_platform": "android",
    "os": "android",
    "ssmix": "a",
    "_rticket": "1752875703408",
    "cdid": "a90f0ed5-8028-413e-a00d-77e931779d00",
    "channel": "googleplay",
    "aid": "1233",
    "app_name": "musical_ly",
    "version_code": "370805",
    "version_name": "37.8.5",
    "manifest_version_code": "2023708050",
    "update_version_code": "2023708050",
    "ab_version": "37.8.5",
    "resolution": "900*1600",
    "dpi": "240",
    "device_type": "NE2211",
    "device_brand": "OnePlus",
    "language": "en",
    "os_api": "28",
    "os_version": "9",
    "ac": "wifi",
    "is_pad": "0",
    "current_region": "TW",
    "app_type": "normal",
    "sys_region": "US",
    "last_install_time": "1752871588",
    "mcc_mnc": "46692",
    "timezone_name": "Asia/Baghdad",
    "carrier_region_v2": "466",
    "residence": "TW",
    "app_language": "en",
    "carrier_region": "TW",
    "timezone_offset": "10800",
    "host_abi": "arm64-v8a",
    "locale": "en-GB",
    "ac2": "wifi",
    "uoo": "0",
    "op_region": "TW",
    "build_number": "37.8.5",
    "region": "GB",
    "ts": "1752875702",
    "iid": "7528525992324908807",
    "device_id": "7528525775047132680",
    "openudid": "7a59d727a58ee91e",
    "support_webview": "1",
    "reg_store_region": "tw",
    "user_selected_region": "0",
    "okhttp_version": "4.2.210.6-tiktok",
    "use_store_region_cookie": "1",
    "app_version":"37.8.5"
    }, dd

def make_follow_params():
    """Generate parameters for follow API"""
    model = "Redmi"
    brand = "Xiaomi"
    build = "RP1A.200720.011"
    
    return {
        'user_id': str(target_user_id),
        'sec_user_id': target_sec_uid,
        'type': "1",
        'channel_id': "3",
        'from': "19",
        'from_pre': "13",
        'previous_page': "homepage_hot",
        'action_time': str(time.time()).replace(".", "")[:13],
        'is_network_available': "true",
        'device_platform': "android",
        'os': "android",
        'ssmix': "a",
        '_rticket': str(time.time()).replace(".", "")[:13],
        'cdid': str(uuid.uuid4()),
        'channel': "googleplay",
        'aid': "1233",
        'app_name': "musical_ly",
        'version_code': "390603",
        'version_name': "39.6.3",
        'manifest_version_code': "2023906030",
        'update_version_code': "2023906030",
        'ab_version': "39.6.3",
        'resolution': "1080*2220",
        'dpi': "440",
        'app_version': "39.6.3",
        'device_type': model,
        'device_brand': brand,
        'language': "en",
        'os_api': "30",
        'os_version': "11",
        'ac': "mobile",
        'is_pad': "0",
        'current_region': "US",
        'app_type': "normal",
        'sys_region': "US",
        'last_install_time': "1741496448",
        'mcc_mnc': "42103",
        'timezone_name': "Asia/Aden",
        'residence': "US",
        'app_language': "en",
        'carrier_region': "US",
        'timezone_offset': "10800",
        'host_abi': "arm64-v8a",
        'locale': "en",
        'ac2': "lte",
        'uoo': "0",
        'op_region': "US",
        'build_number': "39.6.3",
        'region': "US",
        'ts': str(round(random.uniform(1.2, 1.6) * 100000000) * -1),
        'iid': str(random.randint(1, 10**19)),
        'device_id': str(random.randint(1, 10**19)),
        'openudid': str(binascii.hexlify(os.urandom(8)).decode()),
    }

# ===== دوال مساعدة =====
def xor_encrypt(text: str, key: int = 5) -> str:
    return ''.join(hex(ord(c) ^ key)[2:] for c in text)

def generate_password(length=12):
    if length < 8:
        length = 8

    # نضمن وجود حرف صغير + حرف كبير + رقم + "_" إجباري
    password = [
        random.choice(string.ascii_lowercase),
        random.choice(string.ascii_uppercase),
        random.choice(string.digits),
        "_"
    ]

    # بقية الحروف يتم توليدها عشوائيًا
    all_chars = string.ascii_letters + string.digits + "!@#$%^&*()-=+"
    password += [random.choice(all_chars) for _ in range(length - len(password))]

    random.shuffle(password)
    return ''.join(password)

def generate_birthdate(start_year: int = 1990, end_year: int = 2004) -> str:
    year = random.randint(start_year, end_year)
    month = random.randint(1, 12)
    day = random.randint(1, 28)
    return f"{year:04d}-{month:02d}-{day:02d}"

# ===== التفاعل مع Temp-Mail =====
def create_temp_email() -> tuple[str, str]:
    payload = {"min_name_length": 10, "max_name_length": 10}
    resp = requests.post(TM_CREATE_URL, headers=TM_HEADERS, json=payload)
    resp.raise_for_status()
    data = resp.json()
    return data["email"], data["token"]

def fetch_code_from_email(email: str, timeout: int = 60) -> str | None:
    url = TM_MESSAGES_URL.format(email=email)
    for _ in range(timeout):
        resp = requests.get(url, headers=TM_HEADERS)
        resp.raise_for_status()
        for msg in resp.json():
            text = msg.get("subject", "") + "\n" + msg.get("body_text", "")
            m = re.search(r"\b\d{6}\b", text)
            if m:
                return m.group()
        time.sleep(1)
    return None

# ===== وظائف TikTok =====
def send_tiktok_code(session: requests.Session, email: str, params: dict, install_id: str, password: str) -> dict:
    url = "https://api16-normal-c-alisg.tiktokv.com/passport/email/send_code/"
    cookies = {
        "install_id": install_id,
        "passport_csrf_token": "auto",
        "passport_csrf_token_default": "auto",
    }
    session.cookies.update(cookies)
    payload = {
        'rules_version': "v2",
        'password': xor_encrypt(password),
        'account_sdk_source': "app",
        'mix_mode': "1",
        'multi_login': "1",
        'type': "34",
        'email': xor_encrypt(email),
        'email_theme': "2"
    }        
    print(payload)
    m=SignerPy.sign(params=params,payload=payload,cookie=cookies)
    print(m)

    headers = {
        
  'User-Agent': "com.zhiliaoapp.musically/2023708050 (Linux; U; Android 9; en_GB; NE2211; Build/SKQ1.220617.001;tt-ok/3.12.13.16)",
  'Connection': "Keep-Alive",
  'Accept-Encoding': "gzip",
  'X-SS-STUB': m['x-ss-stub'],
  'x-tt-pba-enable': "1",
  'x-bd-kmsv': "0",
  'x-tt-dm-status': "login=1;ct=1;rt=8",
  'X-SS-REQ-TICKET': m['x-ss-req-ticket'],
  'x-bd-client-key': "#yEjw14J8W9l4SfT9U1TO60CXVvhTKWlciV4wIs/yJvoJp9e6R85bFU+QLZlj2NzfUISVioYXoQrs9gx6",
  'x-tt-passport-csrf-token': "13e1ddab691a6a5ed7cd70592d960fe7",
  'tt-ticket-guard-public-key': "BHxT6qq83FTRAnJYjUgFDzwxX14GDgGVWmXnZftx8oJntWW03KYyAqdengSdAMgufFURdqiqF23x6RFV+F4593I=",
  'sdk-version': "2",
  'tt-ticket-guard-iteration-version': "0",
  'tt-ticket-guard-client-data': "eyJyZXFfY29udGVudCI6InRpY2tldCxwYXRoLHRpbWVzdGFtcCIsInJlcV9zaWduIjoiTUVZQ0lRRExiZVFWOHVVUFlYaGRPWHpseEJ2VG5YdUtXUisxQm9WVmtYdW1oa1lQbEFJaEFNdjlNeEdadlR4d3ovc2lrQUNWaFZlSmRISm1wcTR2QkFGMm5nS0JybW1SIiwidGltZXN0YW1wIjoxNzUyODc1NzAxLCJ0c19zaWduIjoidHMuMS4zNWJlNDgzYzc5NGYxMzkyMjA1NTZlODFiMTdkY2UxYzlkZjBjODQ0OGYwYzVjMmY0NmRkMjZjZjdmODU5ODkyMGU3MGI0YmRhODJjMTM4MzZlNWNmYTE4Mzk0ZDcwMjQwZjhhZjE2MzFmMTY1YWU5NjAxMjJlZWZmZDQ1MzNkZCJ9",

  'tt-ticket-guard-version': "3",
  'passport-sdk-settings': "x-tt-token",
  'passport-sdk-sign': "x-tt-token",
  'passport-sdk-version': "6031990",
  'x-tt-bypass-dp': "1",
  'oec-vc-sdk-version': "3.0.5.i18n",
  'x-vc-bdturing-sdk-version': "2.3.8.i18n",
  'x-tt-request-tag': "n=0;nr=011;bg=0",
  'x-tt-pba-enable': "1",
  'X-Ladon': m['x-ladon'],
  'X-Khronos': m['x-khronos'],
  'X-Argus': m['x-argus'],
  'X-Gorgon': m['x-gorgon'],
  
    }
    resp = session.post(url, params=params, data=payload, headers=headers)
    resp.raise_for_status()
    return resp.json()
    


def verify_tiktok_email(session: requests.Session, email: str, code: str, birthdate: str) -> dict:

    url = "https://api16-normal-c-alisg.tiktokv.com/passport/email/register_verify_login/"
    params = {
    "passport-sdk-version": "6031990",
    "device_platform": "android",
    "os": "android",
    "ssmix": "a",
    "_rticket": "1752875715998",
    "cdid": "a90f0ed5-8028-413e-a00d-77e931779d00",
    "channel": "googleplay",
    "aid": "1233",
    "app_name": "musical_ly",
    "version_code": "370805",
    "version_name": "37.8.5",
    "manifest_version_code": "2023708050",
    "update_version_code": "2023708050",
    "ab_version": "37.8.5",
    "resolution": "900*1600",
    "dpi": "240",
    "device_type": "NE2211",
    "device_brand": "OnePlus",
    "language": "en",
    "os_api": "28",
    "os_version": "9",
    "ac": "wifi",
    "is_pad": "0",
    "current_region": "TW",
    "app_type": "normal",
    "sys_region": "US",
    "last_install_time": "1752871588",
    "mcc_mnc": "46692",
    "timezone_name": "Asia/Baghdad",
    "carrier_region_v2": "466",
    "residence": "TW",
    "app_language": "en",
    "carrier_region": "TW",
    "timezone_offset": "10800",
    "host_abi": "arm64-v8a",
    "locale": "en-GB",
    "ac2": "wifi",
    "uoo": "0",
    "op_region": "TW",
    "build_number": "37.8.5",
    "region": "GB",
    "ts": "1752875714",
        "iid": "7528525992324908807",
    "device_id": "7528525775047132680",
    "openudid": "7a59d727a58ee91e",
    "support_webview": "1",
    "reg_store_region": "tw",
    "user_selected_region": "0",
    "okhttp_version": "4.2.210.6-tiktok",
    "use_store_region_cookie": "1",
    "app_version":"37.8.5"
}
    payload = {
        'birthday': birthdate,
        'fixed_mix_mode': "1",
        'code': xor_encrypt(code),
        'account_sdk_source': "app",
        'mix_mode': "1",
        'multi_login': "1",
        'type': "34",
        'email': xor_encrypt(email),
    }
    m=SignerPy.sign(params=params,payload=payload)

    headers = {
  'User-Agent': "com.zhiliaoapp.musically/2023708050 (Linux; U; Android 9; en_GB; NE2211; Build/SKQ1.220617.001;tt-ok/3.12.13.16)",
  'Connection': "Keep-Alive",
  'Accept-Encoding': "gzip",
  'X-SS-STUB': m['x-ss-stub'],
  'x-tt-pba-enable': "1",
  'x-bd-kmsv': "0",
  'x-tt-dm-status': "login=1;ct=1;rt=8",
  'X-SS-REQ-TICKET':  m['x-ss-req-ticket'],
  'x-bd-client-key': "#yEjw14J8W9l4SfT9U1TO60CXVvhTKWlciV4wIs/yJvoJp9e6R85bFU+QLZlj2NzfUISVioYXoQrs9gx6",
  'x-tt-passport-csrf-token': "13e1ddab691a6a5ed7cd70592d960fe7",
  'tt-ticket-guard-public-key': "BHxT6qq83FTRAnJYjUgFDzwxX14GDgGVWmXnZftx8oJntWW03KYyAqdengSdAMgufFURdqiqF23x6RFV+F4593I=",
  'sdk-version': "2",
  'tt-ticket-guard-iteration-version': "0",
  'X-Tt-Token': "0370c890e123ee06efe9bfd83298e202d701f5742061f9f4abf220abb27fdc3f7d8a2389a8db93c3ea4e1a4e24cdf19e194ed15acffd5e582ca1177dc53e71281973c50f7f5a498c43e00a210bb650575fb5c2488922fbbc51cdb25cdb4b960d90767--0a4e0a2088aefe8e956071b58d7e88474a1b08e4021225bcf93fb9044dc0b2164e4680d71220e811fecf461dd5e810309dae1c0fa532912e69b7449d6ce777d95fe44c8dc8b41801220674696b746f6b-3.0.0",
  'tt-ticket-guard-version': "3",
  'passport-sdk-settings': "x-tt-token",
  'passport-sdk-sign': "x-tt-token",
  'passport-sdk-version': "6031990",
  'x-tt-bypass-dp': "1",
  'oec-vc-sdk-version': "3.0.5.i18n",
  'x-vc-bdturing-sdk-version': "2.3.8.i18n",
  'x-tt-request-tag': "n=0;nr=011;bg=0",
  'x-tt-pba-enable': "1",
  'X-Ladon': m['x-ladon'],
  'X-Khronos': m['x-khronos'],
  'X-Argus': m['x-argus'],
  'X-Gorgon': m['x-gorgon'],

    }

    resp = session.post(url, params=params, data=payload, headers=headers)
    resp.raise_for_status()
    return resp.json()
   

def follow_user(session_id, x_tt_token=None):
    """Follow a target user using session ID and optional X-Tt-Token"""
    try:
        model = "Redmi"
        brand = "Xiaomi" 
        build = "RP1A.200720.011"

        params = make_follow_params()

        secret = secrets.token_hex(16)
        cookies = {
            "sessionid": session_id,
            "passport_csrf_token": secret,
            "passport_csrf_token_default": secret,
            "tt-target-idc":'useast1a',
            "sid_tt": session_id,
            "store-country-code-src": 'uid',
            "store-country-code": 'iq',
            "store-idc":'alisg'
        }

        headers = {
            'User-Agent': f"com.zhiliaoapp.musically/2023906030 (Linux; U; Android 11; en; {model}; Build/{build}; Cronet/TTNetVersion:a482972f)",
            'x-tt-passport-csrf-token': secret,
            'Cookie': f"sessionid={session_id}"
        }
        
        # Add X-Tt-Token if available
        if x_tt_token:
            headers['X-Tt-Token'] = x_tt_token

        signature = SignerPy.sign(params=params, cookie=cookies)

        headers.update({
            'x-ss-req-ticket': signature['x-ss-req-ticket'],
            'x-ss-stub': signature['x-ss-stub'],
            'x-argus': signature["x-argus"],
            'x-gorgon': signature["x-gorgon"],
            'x-khronos': signature["x-khronos"],
            'x-ladon': signature["x-ladon"],
        })

        url = "https://api16-normal-c-alisg.ttapis.com/aweme/v1/commit/follow/user/"
        response = requests.get(url, params=params, headers=headers)

        with lock:
            if '"status_code":0' in response.text:
                print(f"{GREEN}[+] Successfully followed {target_username}!{RESET}")
                return True
            else:
                print(f"{RED}[-] Failed to follow {target_username}: {response.text[:100]}{RESET}")
                return False

    except Exception as ex:
        with lock:
            print(f"{RED}[!] ERROR following user | {session_id} -> {str(ex)}{RESET}")
            return False

def get_target_user_info(username):
    """Get user info for the target username"""
    global target_user_id, target_sec_uid
    try:
        user_info = InfoTik.TikTok_Info(username)
        target_user_id = user_info['id']
        target_sec_uid = user_info['secuid']
        print(f"{GREEN}[+] Target user info fetched: ID={target_user_id}, SecUID={target_sec_uid}{RESET}")
        return True
    except Exception as e:
        print(f"{RED}[!] Failed to fetch user info for {username}: {str(e)}{RESET}")
        return False

def create_and_follow_account():
    """Create a TikTok account and immediately follow the target user"""
    try:
        # 1) إنشاء بريد مؤقت
        email, token = create_temp_email()
        print(f"{CYAN}[+] Temporary email: {email}{RESET}")

        # 2) توليد كلمة مرور وتاريخ ميلاد
        password = generate_password(12)
        birthdate = generate_birthdate()
        print(f"{CYAN}[+] Generated password: {password}{RESET}")
        print(f"{CYAN}[+] Generated birthdate: {birthdate}{RESET}")

        # 3) إرسال طلب رمز تيكـتوك
        session = requests.Session()
        params, install_id = make_tiktok_params()
        print(f"{YELLOW}[*] Sending TikTok verification code...{RESET}")
        resp_send = send_tiktok_code(session, email, params, install_id, password)
        if not resp_send:
            print(f"{RED}[-] Empty response from send_code. Skipping...{RESET}")
            return False
        print(f"{GREEN}[+] send_code response: {resp_send}{RESET}")

        # 4) الانتظار وجلب رمز التحقق من البريد
        print(f"{YELLOW}[*] Waiting for email code...{RESET}")
        code = fetch_code_from_email(email, timeout=60)
        if not code:
            print(f"{RED}[-] Failed to retrieve code from email. Skipping...{RESET}")
            return False
        print(f"{GREEN}[+] Received code: {code}{RESET}")

        # 5) التحقق وتسجيل الحساب
        print(f"{YELLOW}[*] Verifying and registering...{RESET}")
        resp_verify = verify_tiktok_email(session, email, code, birthdate)
        if not resp_verify:
            print(f"{RED}[-] Empty response from verify. Skipping...{RESET}")
            return False
        print(f"{GREEN}[+] verify response: {resp_verify}{RESET}")

        # 6) حفظ معلومات الحساب واستخراج session_key
        data = resp_verify.get("data", {})
        session_key = data.get("session_key")
        
        # Fix the X-Tt-Token extraction - get it from response headers or data
        x_tt_token = None
        if hasattr(resp_verify, 'headers'):
            x_tt_token = resp_verify.headers.get("X-Tt-Token")
        if not x_tt_token and isinstance(data, dict):
            x_tt_token = data.get("token") or data.get("x_tt_token")
        
        username = data.get("name")
        
        if session_key:
            # Save account info
            with open("accounts.txt", "a") as f:
                f.write(f"{email}:{password}:{username}\n")
            with open("session.txt", "a") as f:
                f.write(f"{session_key}:{x_tt_token or 'N/A'}:{token}\n")
            print(f"{GREEN}[+] Success! Account created: {username}{RESET}")
            
            # 7) Follow the target user immediately
            print(f"{YELLOW}[*] Attempting to follow {target_username}...{RESET}")
            follow_success = follow_user(session_key, x_tt_token)
            
            if follow_success:
                with open("followed_accounts.txt", "a") as f:
                    f.write(f"{username}:{session_key}:SUCCESS\n")
            else:
                with open("followed_accounts.txt", "a") as f:
                    f.write(f"{username}:{session_key}:FAILED\n")
                    
            return True
        else:
            print(f"{RED}[-] Registration failed or blocked by IP.{RESET}")
            return False
            
    except Exception as e:
        print(f"{RED}[!] Error in create_and_follow_account: {str(e)}{RESET}")
        return False
    
# ===== التدفق الرئيسي =====
if __name__ == "__main__":
    print(f"{LIGHT_BLUE}{'='*50}")
    print("TikTok Account Creator & Auto Follower")
    print(f"{'='*50}{RESET}")
    
    # Get target username to follow
    target_username = input(f"{CYAN}[+] Enter username to follow: {RESET}").strip()
    if not target_username:
        print(f"{RED}[!] Username is required!{RESET}")
        exit()
    
    # Get target user info
    print(f"{YELLOW}[*] Fetching target user information...{RESET}")
    if not get_target_user_info(target_username):
        print(f"{RED}[!] Could not fetch user info. Exiting...{RESET}")
        exit()
    
    # Get number of accounts to create
    try:
        num_accounts = int(input(f"{CYAN}[+] How many accounts to create? (default: 1): {RESET}") or "1")
    except ValueError:
        num_accounts = 1
    
    print(f"{YELLOW}[*] Creating {num_accounts} accounts and following @{target_username}...{RESET}")
    
    successful_accounts = 0
    
    for i in range(num_accounts):
        print(f"\n{LIGHT_BLUE}[*] Creating account {i+1}/{num_accounts}...{RESET}")
        
        if create_and_follow_account():
            successful_accounts += 1
        
        # Add delay between account creations to avoid rate limiting
        if i < num_accounts - 1:
            delay = random.randint(5, 15)
            print(f"{YELLOW}[*] Waiting {delay} seconds before next account...{RESET}")
            time.sleep(delay)
    
    print(f"\n{GREEN}[+] Process completed!")
    print(f"[+] Successfully created and attempted to follow: {successful_accounts}/{num_accounts} accounts")
    print(f"[+] Check 'accounts.txt', 'session.txt', and 'followed_accounts.txt' for details{RESET}")
