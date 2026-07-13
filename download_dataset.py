"""
Direct Dataset Download
Simpler approach that doesn't rely on kaggle command
"""

import os
import urllib.request
import json
from pathlib import Path

def check_kaggle_config():
    """Check if Kaggle config exists"""
    kaggle_json = Path.home() / '.kaggle' / 'kaggle.json'

    if not kaggle_json.exists():
        print("❌ kaggle.json not found!")
        print(f"Expected: {kaggle_json}")
        return False

    try:
        with open(kaggle_json) as f:
            config = json.load(f)
        if 'username' in config and 'key' in config:
            print(f"✅ Found Kaggle credentials for user: {config['username']}")
            return True
    except:
        pass

    print("❌ kaggle.json is invalid")
    return False

def download_with_kaggle_api():
    """Try downloading with kaggle command"""
    import subprocess

    print("📥 Attempting download via kaggle CLI...")
    try:
        result = subprocess.run(
            ['kaggle', 'datasets', 'download', '-d', 'uciml/sms-spam-collection-dataset', '--unzip'],
            capture_output=True,
            text=True,
            timeout=120
        )

        if result.returncode == 0:
            print("✅ Download successful!")
            return True
        else:
            print(f"❌ Download failed: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def download_direct():
    """Download directly from source"""
    print("\n📥 Attempting direct download...")

    # Use direct GitHub link to the dataset
    url = "https://raw.githubusercontent.com/justmarkham/datasets/master/spam.csv"

    try:
        print(f"Downloading from: {url}")
        print("This may take a minute...")

        urllib.request.urlretrieve(url, 'spam.csv')

        # Verify
        if os.path.exists('spam.csv'):
            size = os.path.getsize('spam.csv')
            print(f"✅ Download complete! ({size:,} bytes)")
            return True
    except Exception as e:
        print(f"❌ Direct download failed: {e}")
        return False

def verify_dataset():
    """Verify dataset is valid"""
    if not os.path.exists('spam.csv'):
        print("❌ spam.csv not found!")
        return False

    try:
        import pandas as pd
        df = pd.read_csv('spam.csv', encoding='latin-1')
        print(f"✅ Dataset loaded: {len(df)} emails")
        print(f"   Columns: {list(df.columns)}")
        print(f"   Spam: {sum(df['v1'] == 'spam')}")
        print(f"   Ham: {sum(df['v1'] == 'ham')}")
        return True
    except Exception as e:
        print(f"❌ Error loading dataset: {e}")
        return False

def main():
    print("="*50)
    print("📥 Email Spam Dataset Download")
    print("="*50)

    # Check if already downloaded
    if os.path.exists('spam.csv'):
        print("\n✅ spam.csv already exists!")
        verify_dataset()
        return True

    # Check credentials
    print("\n[1/3] Checking Kaggle credentials...")
    if not check_kaggle_config():
        print("\n⚠️ Kaggle credentials not found!")
        print("But don't worry, trying direct download...")

    # Try Kaggle CLI first
    print("\n[2/3] Trying Kaggle CLI...")
    if download_with_kaggle_api():
        print("\n[3/3] Verifying dataset...")
        return verify_dataset()

    # Try direct download
    print("\n[2/3] Trying direct download (no Kaggle needed)...")
    if download_direct():
        print("\n[3/3] Verifying dataset...")
        return verify_dataset()

    print("\n" + "="*50)
    print("❌ All download methods failed!")
    print("="*50)
    print("""
Try these solutions:

1. Check internet connection
2. Make sure you have ~10MB free space
3. Try running again
4. Check firewall/proxy settings

If still failing, download manually:
- Go to: https://www.kaggle.com/uciml/sms-spam-collection-dataset
- Download spam.csv
- Place in: c:\\Users\\Admin\\Desktop\\email-spam-detector\\
- Run: python train_advanced.py
""")
    return False

if __name__ == '__main__':
    success = main()

    if success:
        print("\n" + "="*50)
        print("🎉 Ready to train!")
        print("="*50)
        print("\nNext: python train_advanced.py")

    input("\nPress Enter to exit...")
