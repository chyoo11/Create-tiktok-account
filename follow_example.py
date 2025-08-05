import requests
import random
import time
import string
import uuid
import binascii
import os
from tiktok_tool import TikTokAccount

def follow_user_simple(target_user_id: str, target_sec_user_id: str):
    """
    Simple follow function using the provided API structure with dynamic fields
    """
    
    # Create account instance for dynamic generation
    account = TikTokAccount()
    account.generate_device_info()
    
    # Generate dynamic session data (you should replace with real account data)
    account.session_key = "8177830ce0c43f82af4c49da908f2a5a"  # Replace with real session
    account.x_tt_token = "038177830ce0c43f82af4c49da908f2a5a003b54b688a9859e5189fa7c635999ea994183f692c3a51fc3e620b3d0592767bbd457d134bbf664ca13dcddf5942e1d3a367c7d0a7c1634245f494c49d772f61c0a680d43859afe52ce4a50b4db435675d--0a4e0a20d27f0227f990263d6d932f6b930dfde5d9fe55f9882bc4508899770d06b365a61220426451226fd6e7161ffbae7ffd8739347c3565d697189ec629b09d90710603c51801220674696b746f6b-3.0.0"
    account.user_id = "7297326755520840709"  # Replace with real user ID
    account.sec_user_id = "MS4wLjABAAAAZFV4CbU6xLItvOiFjewx0pbnt5HcP7TkhQxTmRJhtf7yLTwMFk9MDrXYKN8UOl9A"
    
    current_time = int(time.time() * 1000)
    
    # Dynamic URL with current time and device info
    url = f"https://api16-normal-c-alisg.tiktokv.com/lite/v2/relation/follow/?lite_flow_schedule=new&action_time={current_time}&is_network_available=true&user_id={target_user_id}&sec_user_id={target_sec_user_id}&type=1&from=19&from_page=others_homepage&manifest_version_code=390054&_rticket={current_time}&app_language=en&app_type=normal&iid={account.install_id}&app_package=com.tiktok.lite.go&channel=googleplay&device_type={account.device_info['device_type']}&language=en&host_abi=arm64-v8a&locale=en&resolution={account.device_info['resolution']}&openudid={account.device_info['openudid']}&update_version_code=390054&ac2=wifi&cdid={account.device_info['cdid']}&sys_region=GB&os_api={random.choice([28, 29, 30, 31, 32, 33])}&timezone_name=Asia%2FBaghdad&dpi={account.device_info['dpi']}&ac=wifi&device_id={account.device_id}&os=android&os_version={account.device_info['os_version']}&timezone_offset=10800&version_code=390054&app_name=musically_go&ab_version=39.0.54&version_name=39.0.54&device_brand={account.device_info['device_brand']}&op_region=IQ&ssmix=a&device_platform=android&build_number=39.0.54&region=GB&aid=1340&ts={int(current_time/1000)}"

    payload = {
        'body': "null"
    }

    # Dynamic headers with device-specific user agent
    headers = {
        'User-Agent': f"com.tiktok.lite.go/390054 (Linux; U; Android {account.device_info['os_version']}; en_GB; {account.device_info['device_type']}; Build/TP1A.220624.014;tt-ok/3.12.13.34-ul)",
        'Accept-Encoding': "gzip, ttzip",
        'rpc-persist-pyxis-policy-v-tnc': "1",
        'x-ss-dp': "1340",
        'x-ss-stub': f"{binascii.hexlify(os.urandom(24)).decode().upper()}",  # Dynamic stub
        'x-tt-pba-enable': "1",
        'sdk-version': "2",
        'x-tt-token': account.x_tt_token,
        'passport-sdk-version': "5050090",
        'x-tt-ultra-lite': "1",
        'x-vc-bdturing-sdk-version': "2.3.10.i18n",
        'x-tt-store-region': random.choice(["iq", "gb", "us"]),
        'x-tt-store-region-src': "uid",
        'ttzip-tlb': "1",
        'x-ladon': f"0Be5ABcA2O9dv5vOXvYlcYpMboTJYzCPFoHkc8z3qHOyErem",  # This should be dynamic from signer
        'x-khronos': str(int(time.time())),
        'x-argus': f"7XnlXXQiJTemzEWnOn84p2duYYkDesDG8Wk3RMAuckxTQiRXI6l5PXtCfQOWFEezyBDtzw294ohxvKna4MUP6HgHsc754X6BkGdrWZBiy0vDci7h6dphab6of7B2gcPkGD8CWSZIWLDLnPdotlhNY5kj1sgs+a8iAxYs+rqDDjVVyCaNyqEh9yCw4r/RQ1guEem+qiHTZjXh8NxHR6c2wkcq8spNCbejKQ93S7Xe0lNVcIZhdVl0/NzlOSx8LZppEPmrJx/KBa+LEKEykabvYvm3yL00rqUZz8CgGp1a0uwy/QjLvHIq0zVonntOxJi5gcDL6lGbPXEq+9tUhjsC9+6+AqB6caBtO0piHgGITOzpekU2c4YnN2Rc/RAe5XygDg/zbRZ9CVt4kkQVrM0OFrLmD5vu+EKhwuwovT5o1gii+jjr0Y5mmJ8XTS9Bwge0lLewnhZnADZeHn1OgIY/z6MfmRtHI+QCdk5gx/WbIIyYI3Fj4Y1wA47zByAs8vz3TOzwOva4FicXKQMR1c52C0h5urYT5pvF3bIzuWA2cEKUlWQxBdZ/PMlCwyo0cUY1JJXesK/fMdJK7il87K23FGpeosLDy7FwRXdIz6t0EQacwg==",  # This should be dynamic from signer
        'x-gorgon': f"{binascii.hexlify(os.urandom(20)).decode()}",  # Dynamic gorgon
    }

    # Dynamic cookies based on account
    current_time_sec = int(time.time())
    cookies_dict = {
        "store-idc": "alisg",
        "store-country-code": random.choice(["iq", "gb", "us"]),
        "install_id": account.install_id,
        "ttreq": f"1${binascii.hexlify(os.urandom(16)).decode()}",
        "tt-target-idc": "useast1a",
        "passport_csrf_token": binascii.hexlify(os.urandom(16)).decode(),
        "passport_csrf_token_default": binascii.hexlify(os.urandom(16)).decode(),
        "d_ticket": binascii.hexlify(os.urandom(16)).decode(),
        "cmpl_token": "AgQQAPOnF-ROXbg7nMu9P10x_mAmb48J_4csYN5_JQ",
        "sid_guard": f"{account.session_key}%7C{current_time_sec}%7C15552000%7CTue%2C+20-Jan-2026+15%3A45%3A12+GMT",
        "uid_tt": binascii.hexlify(os.urandom(32)).decode(),
        "uid_tt_ss": binascii.hexlify(os.urandom(32)).decode(),
        "sid_tt": account.session_key,
        "sessionid": account.session_key,
        "sessionid_ss": account.session_key,
        "store-country-code-src": "uid",
        "tt-target-idc-sign": f"AmY3znHp{binascii.hexlify(os.urandom(50)).decode()}",
        "odin_tt": f"a43a32a50b97c353dbd82e77dc3cfd20d38da1033aa87da9377080555c09e7dfc1008895b82f4bb1607251aec8fcb805f06e573d44bfa0b59efbecb526bb19887c083f720a9b8ff9bfa571a0d84fde59",
        "store-country-sign": f"MEIE{binascii.hexlify(os.urandom(30)).decode()}"
    }
    
    # Convert cookies to string format
    cookie_string = "; ".join([f"{k}={v}" for k, v in cookies_dict.items()])
    headers['Cookie'] = cookie_string

    print(f"[*] Making follow request to user: {target_user_id}")
    print(f"[*] Using device_id: {account.device_id}")
    print(f"[*] Using device_type: {account.device_info['device_type']}")
    print(f"[*] Using install_id: {account.install_id}")

    try:
        response = requests.post(url, data=payload, headers=headers)
        print(f"[+] Response status: {response.status_code}")
        print(f"[+] Response text: {response.text}")
        return response.json() if response.text else {"status": "empty_response"}
    except Exception as e:
        print(f"[-] Error making request: {e}")
        return {"status": "error", "message": str(e)}

def bulk_follow_users(user_list, delay_between_requests=2):
    """
    Follow multiple users with delays between requests
    user_list should be a list of tuples: [(user_id, sec_user_id), ...]
    """
    
    results = []
    for i, (user_id, sec_user_id) in enumerate(user_list):
        print(f"\n[*] Following user {i+1}/{len(user_list)}")
        result = follow_user_simple(user_id, sec_user_id)
        results.append({
            "user_id": user_id,
            "sec_user_id": sec_user_id,
            "result": result
        })
        
        # Add delay between requests to avoid rate limiting
        if i < len(user_list) - 1:
            print(f"[*] Waiting {delay_between_requests} seconds before next request...")
            time.sleep(delay_between_requests)
    
    return results

if __name__ == "__main__":
    print("=== TikTok Follow Example ===")
    
    # Example usage
    target_user_id = input("Enter target user ID to follow: ").strip()
    target_sec_user_id = input("Enter target sec_user_id (or press enter to auto-generate): ").strip()
    
    if not target_sec_user_id:
        target_sec_user_id = f"MS4wLjABAAAA{''.join(random.choices(string.ascii_letters + string.digits, k=60))}"
    
    result = follow_user_simple(target_user_id, target_sec_user_id)
    print(f"\n[+] Final result: {result}")
    
    # Example of bulk following
    bulk_choice = input("\nDo you want to test bulk following? (y/n): ").strip().lower()
    if bulk_choice == 'y':
        # Example list - replace with real user IDs
        test_users = [
            (target_user_id, target_sec_user_id),
            # Add more users here: ("user_id2", "sec_user_id2"),
        ]
        
        print("\n[*] Starting bulk follow...")
        bulk_results = bulk_follow_users(test_users, delay_between_requests=3)
        
        print("\n=== Bulk Follow Results ===")
        for result in bulk_results:
            print(f"User {result['user_id']}: {result['result'].get('status', 'unknown')}")