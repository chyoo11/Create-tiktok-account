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
from concurrent.futures import ThreadPoolExecutor
import json
import hashlib
from datetime import datetime

# ===== Global Settings =====
# Temp-mail headers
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

class TikTokAccount:
    def __init__(self):
        self.session = requests.Session()
        self.email = None
        self.password = None
        self.username = None
        self.session_key = None
        self.x_tt_token = None
        self.cookies = {}
        self.device_info = {}
        self.user_id = None
        self.sec_user_id = None
        self.install_id = None
        self.device_id = None
        
    def generate_device_info(self):
        """Generate dynamic device information for each request"""
        device_brands = ["samsung", "OnePlus", "Xiaomi", "Huawei", "OPPO", "Vivo", "Realme"]
        device_types = ["SM-A127F", "NE2211", "MI 11", "P40 Pro", "CPH2365", "V2134", "RMX3371"]
        android_versions = ["12", "13", "11", "10", "9"]
        
        brand = random.choice(device_brands)
        device_type = random.choice(device_types)
        android_version = random.choice(android_versions)
        
        # Generate unique IDs
        self.device_id = str(random.randint(7000000000000000000, 7999999999999999999))
        self.install_id = str(random.randint(7000000000000000000, 7999999999999999999))
        openudid = ''.join(random.choices('0123456789abcdef', k=16))
        cdid = str(uuid.uuid4())
        
        self.device_info = {
            "device_brand": brand.lower(),
            "device_type": device_type,
            "os_version": android_version,
            "device_id": self.device_id,
            "install_id": self.install_id,
            "openudid": openudid,
            "cdid": cdid,
            "resolution": f"{random.choice(['720', '1080', '1440'])}*{random.choice(['1467', '1920', '2560'])}",
            "dpi": str(random.choice([240, 300, 320, 480])),
        }
        return self.device_info

    def make_tiktok_params(self, action_type="register"):
        """Generate dynamic TikTok parameters based on device info"""
        current_time = int(time.time() * 1000)
        
        base_params = {
            "passport-sdk-version": "6031990",
            "device_platform": "android",
            "os": "android", 
            "ssmix": "a",
            "_rticket": str(current_time),
            "cdid": self.device_info["cdid"],
            "channel": "googleplay",
            "aid": "1233" if action_type == "register" else "1340",
            "app_name": "musical_ly" if action_type == "register" else "musically_go",
            "version_code": "370805" if action_type == "register" else "390054",
            "version_name": "37.8.5" if action_type == "register" else "39.0.54",
            "manifest_version_code": "2023708050" if action_type == "register" else "390054",
            "update_version_code": "2023708050" if action_type == "register" else "390054",
            "ab_version": "37.8.5" if action_type == "register" else "39.0.54",
            "resolution": self.device_info["resolution"],
            "dpi": self.device_info["dpi"],
            "device_type": self.device_info["device_type"],
            "device_brand": self.device_info["device_brand"],
            "language": "en",
            "os_api": str(random.choice([28, 29, 30, 31, 32, 33])),
            "os_version": self.device_info["os_version"],
            "ac": "wifi",
            "ac2": "wifi",
            "is_pad": "0",
            "current_region": random.choice(["GB", "US", "TW"]),
            "app_type": "normal",
            "sys_region": random.choice(["GB", "US", "IQ"]),
            "last_install_time": str(current_time // 1000 - random.randint(3600, 86400)),
            "mcc_mnc": random.choice(["46692", "310260", "23415"]),
            "timezone_name": "Asia/Baghdad",
            "carrier_region_v2": "466",
            "residence": random.choice(["GB", "US", "TW"]),
            "app_language": "en",
            "carrier_region": random.choice(["GB", "US", "TW"]),
            "timezone_offset": "10800",
            "host_abi": "arm64-v8a",
            "locale": "en-GB",
            "uoo": "0",
            "op_region": random.choice(["GB", "US", "TW", "IQ"]),
            "build_number": "37.8.5" if action_type == "register" else "39.0.54",
            "region": "GB",
            "ts": str(current_time // 1000),
            "iid": self.install_id,
            "device_id": self.device_id,
            "openudid": self.device_info["openudid"],
            "support_webview": "1",
            "reg_store_region": random.choice(["gb", "us", "tw"]),
            "user_selected_region": "0",
            "okhttp_version": "4.2.210.6-tiktok",
            "use_store_region_cookie": "1",
            "app_version": "37.8.5" if action_type == "register" else "39.0.54"
        }
        
        # Add follow-specific parameters
        if action_type == "follow":
            follow_params = {
                "lite_flow_schedule": "new",
                "action_time": str(current_time),
                "is_network_available": "true",
                "user_id": self.user_id,
                "sec_user_id": self.sec_user_id,
                "type": "1",
                "from": "19",
                "from_page": "others_homepage",
                "app_package": "com.tiktok.lite.go"
            }
            base_params.update(follow_params)
            
        return base_params

    def generate_dynamic_cookies(self, action_type="register"):
        """Generate dynamic cookies based on account and device info"""
        current_time = int(time.time())
        
        base_cookies = {
            "store-idc": "alisg",
            "store-country-code": random.choice(["gb", "us", "iq"]),
            "install_id": self.install_id,
            "ttreq": f"1${binascii.hexlify(os.urandom(16)).decode()}",
            "tt-target-idc": "useast1a",
        }
        
        if action_type == "register":
            register_cookies = {
                "passport_csrf_token": "auto",
                "passport_csrf_token_default": "auto",
            }
            base_cookies.update(register_cookies)
        else:
            # Cookies for logged-in user (follow action)
            if self.session_key and self.x_tt_token:
                logged_cookies = {
                    "passport_csrf_token": binascii.hexlify(os.urandom(16)).decode(),
                    "passport_csrf_token_default": binascii.hexlify(os.urandom(16)).decode(),
                    "d_ticket": binascii.hexlify(os.urandom(16)).decode(),
                    "cmpl_token": f"AgQQAPOnF-ROXbg7nMu9P10x_mAmb48J_4csYN5_JQ",
                    "sid_guard": f"{self.session_key}%7C{current_time}%7C15552000%7CTue%2C+20-Jan-2026+15%3A45%3A12+GMT",
                    "uid_tt": binascii.hexlify(os.urandom(32)).decode(),
                    "uid_tt_ss": binascii.hexlify(os.urandom(32)).decode(),
                    "sid_tt": self.session_key,
                    "sessionid": self.session_key,
                    "sessionid_ss": self.session_key,
                    "store-country-code-src": "uid",
                    "tt-target-idc-sign": f"AmY3znHp{binascii.hexlify(os.urandom(50)).decode()}",
                    "odin_tt": f"a43a32a50b97c353dbd82e77dc3cfd20d38da1033aa87da9377080555c09e7dfc1008895b82f4bb1607251aec8fcb805f06e573d44bfa0b59efbecb526bb19887c083f720a9b8ff9bfa571a0d84fde59",
                    "store-country-sign": f"MEIE{binascii.hexlify(os.urandom(30)).decode()}"
                }
                base_cookies.update(logged_cookies)
        
        self.cookies = base_cookies
        return base_cookies

    def generate_dynamic_headers(self, action_type="register", signed_data=None):
        """Generate dynamic headers based on action type and signed data"""
        current_time = int(time.time())
        
        base_headers = {
            'Accept-Encoding': "gzip, ttzip" if action_type == "follow" else "gzip",
            'Connection': "Keep-Alive",
            'sdk-version': "2",
        }
        
        if action_type == "register":
            register_headers = {
                'User-Agent': f"com.zhiliaoapp.musically/2023708050 (Linux; U; Android {self.device_info['os_version']}; en_GB; {self.device_info['device_type']}; Build/SKQ1.220617.001;tt-ok/3.12.13.16)",
                'x-tt-pba-enable': "1",
                'x-bd-kmsv': "0",
                'x-tt-dm-status': "login=1;ct=1;rt=8",
                'x-bd-client-key': "#yEjw14J8W9l4SfT9U1TO60CXVvhTKWlciV4wIs/yJvoJp9e6R85bFU+QLZlj2NzfUISVioYXoQrs9gx6",
                'x-tt-passport-csrf-token': "13e1ddab691a6a5ed7cd70592d960fe7",
                'tt-ticket-guard-public-key': "BHxT6qq83FTRAnJYjUgFDzwxX14GDgGVWmXnZftx8oJntWW03KYyAqdengSdAMgufFURdqiqF23x6RFV+F4593I=",
                'tt-ticket-guard-iteration-version': "0",
                'tt-ticket-guard-client-data': f"eyJyZXFfY29udGVudCI6InRpY2tldCxwYXRoLHRpbWVzdGFtcCIsInJlcV9zaWduIjoiTUVZQ0lRRExiZVFWOHVVUFlYaGRPWHpseEJ2VG5YdUtXUisxQm9WVmtYdW1oa1lQbEFJaEFNdjlNeEdadlR4d3ovc2lrQUNWaFZlSmRISm1wcTR2QkFGMm5nS0JybW1SIiwidGltZXN0YW1wIjp7current_time}LCJ0c19zaWduIjoidHMuMS4zNWJlNDgzYzc5NGYxMzkyMjA1NTZlODFiMTdkY2UxYzlkZjBjODQ0OGYwYzVjMmY0NmRkMjZjZjdmODU5ODkyMGU3MGI0YmRhODJjMTM4MzZlNWNmYTE4Mzk0ZDcwMjQwZjhhZjE2MzFmMTY1YWU5NjAxMjJlZWZmZDQ1MzNkZCJ9",
                'tt-ticket-guard-version': "3",
                'passport-sdk-settings': "x-tt-token",
                'passport-sdk-sign': "x-tt-token", 
                'passport-sdk-version': "6031990",
                'x-tt-bypass-dp': "1",
                'oec-vc-sdk-version': "3.0.5.i18n",
                'x-vc-bdturing-sdk-version': "2.3.8.i18n",
                'x-tt-request-tag': "n=0;nr=011;bg=0",
            }
            base_headers.update(register_headers)
        else:
            # Headers for follow action
            follow_headers = {
                'User-Agent': f"com.tiktok.lite.go/390054 (Linux; U; Android {self.device_info['os_version']}; en_GB; {self.device_info['device_type']}; Build/TP1A.220624.014;tt-ok/3.12.13.34-ul)",
                'rpc-persist-pyxis-policy-v-tnc': "1",
                'x-ss-dp': "1340",
                'x-tt-pba-enable': "1",
                'passport-sdk-version': "5050090",
                'x-tt-ultra-lite': "1",
                'x-vc-bdturing-sdk-version': "2.3.10.i18n",
                'x-tt-store-region': random.choice(["iq", "gb", "us"]),
                'x-tt-store-region-src': "uid",
                'ttzip-tlb': "1",
            }
            base_headers.update(follow_headers)
            
            # Add x-tt-token if available
            if self.x_tt_token:
                base_headers['x-tt-token'] = self.x_tt_token
        
        # Add signed headers if provided
        if signed_data:
            signed_headers = {
                'X-SS-STUB': signed_data.get('x-ss-stub', ''),
                'X-SS-REQ-TICKET': signed_data.get('x-ss-req-ticket', ''),
                'X-Ladon': signed_data.get('x-ladon', ''),
                'X-Khronos': signed_data.get('x-khronos', str(current_time)),
                'X-Argus': signed_data.get('x-argus', ''),
                'X-Gorgon': signed_data.get('x-gorgon', ''),
            }
            base_headers.update(signed_headers)
            
        return base_headers

# ===== Helper Functions =====
def xor_encrypt(text: str, key: int = 5) -> str:
    return ''.join(hex(ord(c) ^ key)[2:] for c in text)

def generate_password(length=12):
    if length < 8:
        length = 8
    password = [
        random.choice(string.ascii_lowercase),
        random.choice(string.ascii_uppercase),
        random.choice(string.digits),
        "_"
    ]
    all_chars = string.ascii_letters + string.digits + "!@#$%^&*()-=+"
    password += [random.choice(all_chars) for _ in range(length - len(password))]
    random.shuffle(password)
    return ''.join(password)

def generate_birthdate(start_year: int = 1990, end_year: int = 2004) -> str:
    year = random.randint(start_year, end_year)
    month = random.randint(1, 12)
    day = random.randint(1, 28)
    return f"{year:04d}-{month:02d}-{day:02d}"

# ===== Temp-Mail Functions =====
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

# ===== TikTok Functions =====
def send_tiktok_code(account: TikTokAccount, email: str, password: str) -> dict:
    url = "https://api16-normal-c-alisg.tiktokv.com/passport/email/send_code/"
    
    params = account.make_tiktok_params("register")
    cookies = account.generate_dynamic_cookies("register")
    account.session.cookies.update(cookies)
    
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
    
    signed_data = SignerPy.sign(params=params, payload=payload, cookie=cookies)
    headers = account.generate_dynamic_headers("register", signed_data)
    
    resp = account.session.post(url, params=params, data=payload, headers=headers)
    resp.raise_for_status()
    return resp.json()

def verify_tiktok_email(account: TikTokAccount, email: str, code: str, birthdate: str) -> dict:
    url = "https://api16-normal-c-alisg.tiktokv.com/passport/email/register_verify_login/"
    
    params = account.make_tiktok_params("register")
    params["_rticket"] = str(int(time.time() * 1000))
    params["ts"] = str(int(time.time()))
    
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
    
    signed_data = SignerPy.sign(params=params, payload=payload)
    headers = account.generate_dynamic_headers("register", signed_data)
    
    if signed_data.get('x-tt-token'):
        headers['X-Tt-Token'] = signed_data['x-tt-token']
    
    resp = account.session.post(url, params=params, data=payload, headers=headers)
    resp.raise_for_status()
    return resp.json()

def follow_user(account: TikTokAccount, target_user_id: str, target_sec_user_id: str) -> dict:
    """Follow a user using the dynamic account data"""
    
    # Generate new device ID for this follow request
    account.generate_device_info()
    
    url = "https://api16-normal-c-alisg.tiktokv.com/lite/v2/relation/follow/"
    
    # Set target user info for follow request
    account.user_id = account.user_id or str(random.randint(7000000000000000000, 7999999999999999999))
    account.sec_user_id = account.sec_user_id or f"MS4wLjABAAAA{''.join(random.choices(string.ascii_letters + string.digits, k=60))}"
    
    params = account.make_tiktok_params("follow")
    params.update({
        "user_id": target_user_id,
        "sec_user_id": target_sec_user_id,
    })
    
    cookies = account.generate_dynamic_cookies("follow")
    account.session.cookies.update(cookies)
    
    payload = {'body': "null"}
    
    # Generate new signed data for follow request
    signed_data = SignerPy.sign(params=params, payload=payload, cookie=cookies)
    headers = account.generate_dynamic_headers("follow", signed_data)
    
    # Update cookies string for the request
    cookie_string = "; ".join([f"{k}={v}" for k, v in cookies.items()])
    headers['Cookie'] = cookie_string
    
    print(f"[*] Following user {target_user_id} with device_id: {account.device_id}")
    print(f"[*] Using session_key: {account.session_key[:20]}..." if account.session_key else "[*] No session key")
    
    resp = account.session.post(url, params=params, data=payload, headers=headers)
    
    try:
        return resp.json()
    except:
        return {"status": "error", "response_text": resp.text, "status_code": resp.status_code}

def create_account():
    """Create a new TikTok account and return the account object"""
    
    account = TikTokAccount()
    account.generate_device_info()
    
    # 1) Create temporary email
    email, token = create_temp_email()
    print(f"[+] Temporary email: {email}")
    
    # 2) Generate password and birthdate
    password = generate_password(12)
    birthdate = generate_birthdate()
    print(f"[+] Generated password: {password}")
    print(f"[+] Generated birthdate: {birthdate}")
    
    account.email = email
    account.password = password
    
    # 3) Send TikTok verification code
    print("[*] Sending TikTok verification code...")
    resp_send = send_tiktok_code(account, email, password)
    if not resp_send:
        print("[-] Empty response from send_code. Skipping...")
        return None
    print(f"[+] send_code response: {resp_send}")
    
    # 4) Wait and fetch verification code from email
    print("[*] Waiting for email code...")
    code = fetch_code_from_email(email, timeout=60)
    if not code:
        print("[-] Failed to retrieve code from email. Skipping...")
        return None
    print(f"[+] Received code: {code}")
    
    # 5) Verify and register account
    print("[*] Verifying and registering...")
    resp_verify = verify_tiktok_email(account, email, code, birthdate)
    if not resp_verify:
        print("[-] Empty response from verify. Skipping...")
        return None
    print(f"[+] verify response: {resp_verify}")
    
    # 6) Extract account information
    data = resp_verify.get("data", {})
    account.session_key = data.get("session_key")
    account.x_tt_token = data.get("token")
    account.username = data.get("name")
    account.user_id = data.get("user_id", str(random.randint(7000000000000000000, 7999999999999999999)))
    account.sec_user_id = data.get("sec_user_id", f"MS4wLjABAAAA{''.join(random.choices(string.ascii_letters + string.digits, k=60))}")
    
    if account.session_key:
        # Save account info
        with open("accounts.txt", "a") as f:
            f.write(f"{email}:{password}:{account.username}:{account.user_id}:{account.sec_user_id}\n")
        with open("sessions.txt", "a") as f:
            f.write(f"{account.session_key}:{account.x_tt_token}:{account.device_id}:{account.install_id}\n")
        print(f"[+] Success! Account created: {account.username}")
        return account
    else:
        print("[-] Registration failed or blocked by IP.")
        return None

def main():
    """Main function to demonstrate account creation and following"""
    
    print("=== TikTok Account Creator & Follow Tool ===")
    
    while True:
        print("\n1. Create new account")
        print("2. Use existing account to follow")
        print("3. Create account and follow user")
        print("4. Exit")
        
        choice = input("\nSelect option (1-4): ").strip()
        
        if choice == "1":
            account = create_account()
            if account:
                print(f"Account created successfully: {account.username}")
                
        elif choice == "2":
            # Load existing account
            try:
                with open("accounts.txt", "r") as f:
                    lines = f.readlines()
                if not lines:
                    print("No accounts found. Create an account first.")
                    continue
                    
                print("\nAvailable accounts:")
                for i, line in enumerate(lines):
                    parts = line.strip().split(":")
                    if len(parts) >= 3:
                        print(f"{i+1}. {parts[2]} ({parts[0]})")
                
                acc_choice = int(input("Select account: ")) - 1
                if 0 <= acc_choice < len(lines):
                    parts = lines[acc_choice].strip().split(":")
                    
                    # Create account object from saved data
                    account = TikTokAccount()
                    account.generate_device_info()
                    account.email = parts[0]
                    account.password = parts[1] 
                    account.username = parts[2] if len(parts) > 2 else "Unknown"
                    account.user_id = parts[3] if len(parts) > 3 else str(random.randint(7000000000000000000, 7999999999999999999))
                    account.sec_user_id = parts[4] if len(parts) > 4 else f"MS4wLjABAAAA{''.join(random.choices(string.ascii_letters + string.digits, k=60))}"
                    
                    # Load session data
                    try:
                        with open("sessions.txt", "r") as sf:
                            session_lines = sf.readlines()
                        if acc_choice < len(session_lines):
                            session_parts = session_lines[acc_choice].strip().split(":")
                            account.session_key = session_parts[0] if len(session_parts) > 0 else None
                            account.x_tt_token = session_parts[1] if len(session_parts) > 1 else None
                    except:
                        print("[-] Could not load session data")
                    
                    target_user_id = input("Enter target user ID to follow: ").strip()
                    target_sec_user_id = input("Enter target sec_user_id (or press enter for auto-generate): ").strip()
                    
                    if not target_sec_user_id:
                        target_sec_user_id = f"MS4wLjABAAAA{''.join(random.choices(string.ascii_letters + string.digits, k=60))}"
                    
                    result = follow_user(account, target_user_id, target_sec_user_id)
                    print(f"Follow result: {result}")
                    
            except Exception as e:
                print(f"Error: {e}")
                
        elif choice == "3":
            account = create_account()
            if account:
                target_user_id = input("Enter target user ID to follow: ").strip()
                target_sec_user_id = input("Enter target sec_user_id (or press enter for auto-generate): ").strip()
                
                if not target_sec_user_id:
                    target_sec_user_id = f"MS4wLjABAAAA{''.join(random.choices(string.ascii_letters + string.digits, k=60))}"
                
                print(f"[*] Following user with newly created account...")
                result = follow_user(account, target_user_id, target_sec_user_id)
                print(f"Follow result: {result}")
                
        elif choice == "4":
            print("Goodbye!")
            break
            
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()