from market.instrument_downloader import download_instrument_master

print("===== DOWNLOADING INSTRUMENT MASTER =====")

file_path = download_instrument_master()

print("\nDownload Successful!")
print(f"Saved File: {file_path}")