"""Cloud API constants for Sub-Zero Group.

These values are extracted from the public Sub-Zero Owner's App
and are required for cloud API communication. They are not user secrets.
"""

API_BASE = "https://prod.iot.subzero.com"
SUBSCRIPTION_KEY = "e88bf0b60baf441583f822fa9ba9c895"

B2C_TENANT = "SubZeroB2CPrd.onmicrosoft.com"
B2C_HOST = "login.subzero-wolf.com"
B2C_POLICY = "B2C_1A_SIGNUP_SIGNIN"
CLIENT_ID = "6eefabd0-49a3-4b92-b329-81b9f638e940"
REDIRECT_URI = "msauth.com.subzero.group.owners.app://auth"
AUTHORIZE_URL = f"https://{B2C_HOST}/{B2C_TENANT}/{B2C_POLICY}/oauth2/v2.0/authorize"
TOKEN_URL = f"https://{B2C_HOST}/{B2C_TENANT}/{B2C_POLICY}/oauth2/v2.0/token"
SCOPES = "openid offline_access"
# Since ~2026-12-24 the prod API backend rejects (empty HTTP 403) any request
# whose User-Agent doesn't start with "Dart/". This is dart:io's default UA, which
# the official Flutter app sends (Owner's App 4.7.2 is built on Dart 3.13).
# Update it alongside new app releases.
USER_AGENT = "Dart/3.13 (dart:io)"
