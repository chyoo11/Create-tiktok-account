# TikTok Account Creator & Follow Tool

A comprehensive Python tool for creating TikTok accounts and following users with dynamic device fingerprinting and session management.

## Features

- **Account Creation**: Automated TikTok account registration with temporary emails
- **Follow Users**: Follow TikTok users using the official API
- **Dynamic Device Info**: Generates unique device fingerprints for each request
- **Session Management**: Saves and loads account sessions for reuse
- **Anti-Detection**: Dynamic headers, cookies, and parameters to avoid detection
- **Bulk Operations**: Support for following multiple users

## Files Overview

- `tiktok_tool.py` - Main comprehensive tool with account creation and follow functionality
- `follow_example.py` - Simple example showing how to use the follow API directly
- `main` - Your original account creation script (preserved)

## Requirements

```bash
pip install requests SignerPy
```

## Usage

### 1. Basic Usage - Run the Main Tool

```bash
python tiktok_tool.py
```

This will present you with a menu:
1. Create new account
2. Use existing account to follow
3. Create account and follow user
4. Exit

### 2. Account Creation

The tool automatically:
- Creates temporary email addresses
- Generates secure passwords and birthdates
- Handles TikTok verification codes
- Saves account data to `accounts.txt` and `sessions.txt`

### 3. Following Users

#### Using Existing Accounts
```python
from tiktok_tool import TikTokAccount, follow_user

# Load existing account or create new one
account = create_account()

# Follow a user
result = follow_user(account, "target_user_id", "target_sec_user_id")
print(result)
```

#### Using the Simple Follow Function
```python
from follow_example import follow_user_simple

# Follow using the direct API approach
result = follow_user_simple("7297326755520840709", "MS4wLjABAAAAZFV4CbU6xLItvOiFjewx0pbnt5HcP7TkhQxTmRJhtf7yLTwMFk9MDrXYKN8UOl9A")
```

## Key Features Explained

### Dynamic Device Generation
Each request generates unique:
- Device ID (19-digit number)
- Install ID (19-digit number) 
- OpenUDID (16-character hex)
- CDID (UUID format)
- Device brand, type, OS version
- Screen resolution and DPI

### Dynamic Headers & Cookies
- User-Agent strings match device info
- Timestamps are current and realistic
- Session cookies use real account data
- All signing headers (X-Argus, X-Gorgon, etc.) are generated dynamically

### Account Management
- Accounts saved in format: `email:password:username:user_id:sec_user_id`
- Sessions saved in format: `session_key:x_tt_token:device_id:install_id`
- Automatic loading and session restoration

## Configuration

### Important Variables to Update

In `follow_example.py`, replace these with real account data:
```python
account.session_key = "your_real_session_key"
account.x_tt_token = "your_real_x_tt_token" 
account.user_id = "your_real_user_id"
account.sec_user_id = "your_real_sec_user_id"
```

### Device Fingerprinting
The tool supports multiple device brands and types:
- Samsung, OnePlus, Xiaomi, Huawei, OPPO, Vivo, Realme
- Various Android versions (9-13)
- Different screen resolutions and DPIs

## API Structure

### Follow API Endpoint
```
POST https://api16-normal-c-alisg.tiktokv.com/lite/v2/relation/follow/
```

### Required Parameters (Dynamically Generated)
- `action_time` - Current timestamp in milliseconds
- `device_id` - Unique 19-digit device identifier
- `user_id` - Target user to follow
- `sec_user_id` - Target user's secure identifier
- `_rticket` - Request timestamp
- `iid` - Install ID
- And many more...

### Required Headers (Dynamically Generated)
- `User-Agent` - Device-specific user agent
- `x-tt-token` - Account authentication token
- `x-argus` - Anti-bot signature
- `x-gorgon` - Request signature
- `x-khronos` - Timestamp signature
- And many more...

## Security Features

1. **Dynamic Timestamps**: All timestamps are current and realistic
2. **Unique Device IDs**: New device fingerprint for each request
3. **Session Rotation**: Supports multiple accounts and sessions
4. **Request Delays**: Built-in delays to avoid rate limiting
5. **Error Handling**: Graceful handling of API errors and blocks

## Example Output

```
=== TikTok Account Creator & Follow Tool ===

1. Create new account
2. Use existing account to follow  
3. Create account and follow user
4. Exit

Select option (1-4): 1

[+] Temporary email: testuser123@temp-mail.io
[+] Generated password: Ax9_mK2pL@4n
[+] Generated birthdate: 1995-07-15
[*] Sending TikTok verification code...
[+] send_code response: {'message': 'success'}
[*] Waiting for email code...
[+] Received code: 123456
[*] Verifying and registering...
[+] verify response: {'data': {'session_key': '...', 'username': 'user123'}}
[+] Success! Account created: user123
```

## Troubleshooting

### Common Issues

1. **Empty Response**: Check if your IP is blocked or rate limited
2. **Invalid Session**: Regenerate account session tokens
3. **Device Detection**: The tool automatically generates new device fingerprints
4. **Rate Limiting**: Use delays between requests (built-in)

### Error Codes
- `400`: Invalid parameters - check your user IDs
- `401`: Authentication failed - regenerate tokens
- `429`: Rate limited - wait and retry
- `403`: Blocked - change IP or device fingerprint

## Notes

- Always respect TikTok's Terms of Service
- Use reasonable delays between requests
- Monitor for IP blocks or rate limiting
- Keep account sessions secure and private
- This tool is for educational purposes

## Legal Disclaimer

This tool is provided for educational and research purposes only. Users are responsible for complying with TikTok's Terms of Service and applicable laws. The developers are not responsible for any misuse of this tool.